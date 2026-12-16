-- Not Kâğıdı: masaustunde hizli not kagidi
-- Notlar kurulum klasorunun disinda (SETTINGSPATH) durur, guncelleme ya da yeniden kurulumda silinmez.
local notes = {}
local MAX = 12
local armed, armedAt = nil, 0
local editIdx = 0          -- 0 = yeni not, >0 = o notu duzenle
local status, statusAt = '', 0
local clearArmed, clearAt = false, 0

THEMES = {'pembe','sari','mavi','yesil','lila'}
-- Tasarim (pastel / sade) x mod (acik / koyu) x renk: build.py bu tabloyu tools/tema.py'den doldurur
-- @PALETTES@

local function V(name) return SKIN:GetVariable(name) or '' end

-- ---------- files on any Windows user name ----------
-- Lua's io.open gets the path as UTF-8, but Windows reads it in the old ANSI code page,
-- so with a user name like "Çağla" or "Gülşen" nothing could be saved and the colour
-- never changed. Try the path in the Turkish and Western code pages too, and if that
-- still fails keep the small data files in Variables.inc with Rainmeter's own writer,
-- which handles every path.
local rawOpen = io.open
local TR = {[0x11E] = 0xD0, [0x11F] = 0xF0, [0x130] = 0xDD, [0x131] = 0xFD, [0x15E] = 0xDE, [0x15F] = 0xFE}
local function toCp(s, turkish)
  local out, i = {}, 1
  while i <= #s do
    local c = s:byte(i)
    local cp, n
    if c < 0x80 then cp, n = c, 1
    elseif c >= 0xC2 and c < 0xE0 and i < #s then cp, n = (c - 0xC0) * 64 + (s:byte(i + 1) - 0x80), 2
    else return nil end
    if cp < 0x80 or (cp >= 0xA0 and cp <= 0xFF and not (turkish and (cp == 0xD0 or cp == 0xDD or cp == 0xDE or cp == 0xF0 or cp == 0xFD or cp == 0xFE))) then
      out[#out + 1] = string.char(cp)
    elseif turkish and TR[cp] then
      out[#out + 1] = string.char(TR[cp])
    else
      return nil
    end
    i = i + n
  end
  return table.concat(out)
end
-- only these small files may fall back into Variables.inc (never logs)
local KV_FILES = {'%-notlar%.txt$', '%-tema%.txt$'}
local function kvKey(path) return 'KV_' .. ((path:match('[^\\/]+$') or path):gsub('[^%w]', '_')) end
local function kvEnc(t) return (t:gsub('[%%#%[%]"\r\n]', function(ch) return string.format('%%%02X', ch:byte()) end)) end
local function kvDec(t) return (t:gsub('%%(%x%x)', function(h) return string.char(tonumber(h, 16)) end)) end
function io.open(path, mode)
  mode = mode or 'r'
  local f = rawOpen(path, mode)
  if f then return f end
  if path:find('[\128-\255]') then
    for _, turkish in ipairs({true, false}) do
      local p = toCp(path, turkish)
      if p then
        f = rawOpen(p, mode)
        if f then return f end
      end
    end
  end
  local keep = false
  for _, pat in ipairs(KV_FILES) do if path:find(pat) then keep = true end end
  if not keep then return nil end
  local key = kvKey(path)
  local m = mode:sub(1, 1)
  if m == 'w' then
    local buf = {}
    return {
      write = function(self, ...) for _, x in ipairs({...}) do buf[#buf + 1] = tostring(x) end end,
      close = function()
        local v = kvEnc((table.concat(buf):gsub('^\239\187\191', '')))
        SKIN:Bang('!SetVariable', key, v)
        SKIN:Bang('!WriteKeyValue', 'Variables', key, v, SKIN:GetVariable('@') .. 'Variables.inc')
      end,
    }
  end
  if m ~= 'r' then return nil end
  local v = SKIN:GetVariable(key) or ''
  if v == '' then return nil end
  local text = kvDec(v)
  local it = (text:sub(-1) == '\n' and text or (text .. '\n')):gmatch('(.-)\n')
  return {
    lines = function() return it end,
    read = function(self, how) if how == '*a' then return text end return it() end,
    close = function() end,
  }
end
local function set(k, v) SKIN:Bang('!SetVariable', k, tostring(v)) end
local function L(k) return SKIN:GetVariable('T_' .. k) or k end
local function trim(s) return ((s or ''):gsub('^%s+', ''):gsub('%s+$', '')) end
-- only line breaks would break the file; a '|' inside a note is fine (the reader splits at the first one)
local function flat(s) return (trim((s or ''):gsub('[\r\n]', ' '))) end

-- ---------- notes on disk: one line per note, "0|text" or "1|text" (1 = done) ----------
local function notesPath() return V('SETTINGSPATH') .. V('Sk') .. '-notlar.txt' end

local function loadNotes()
  notes = {}
  local f = io.open(notesPath(), 'rb')
  if not f then return false end
  for raw in f:lines() do
    local line = raw:gsub('\r', ''):gsub('^\239\187\191', '')
    local d, t = line:match('^([01])|(.*)$')
    if d and trim(t) ~= '' and #notes < MAX then notes[#notes + 1] = {done = (d == '1'), t = t} end
  end
  f:close()
  return true
end

local function saveNotes()
  local f = io.open(notesPath(), 'wb')
  if not f then status = L('SaveFail'); statusAt = os.time(); return end
  for _, n in ipairs(notes) do f:write((n.done and '1' or '0') .. '|' .. flat(n.t) .. '\n') end
  f:close()
end

-- ---------- colour, design and dark mode ----------
-- tema dosyasi: "renk|tasarim|mod" (eski kurulumlarda yalnizca "renk")
local function themePath() return V('SETTINGSPATH') .. V('Sk') .. '-tema.txt' end
local function cur()
  local st = V('Style'); if st ~= 'sade' then st = 'pastel' end
  local md = V('Mode'); if md ~= 'koyu' then md = 'acik' end
  local th = V('Theme'); if th == '' then th = 'pembe' end
  return th, st, md
end
local function writeTheme(th, st, md)
  local p = PALETTES[st .. '/' .. md .. '/' .. th]
  if not p then return false end
  -- Rainmeter's own bang, not io.open: it writes on every Windows user name
  local inc = V('@') .. 'Tema.inc'
  for k, v in pairs(p) do SKIN:Bang('!WriteKeyValue', 'Variables', k, v, inc) end
  return true
end
local function applyTheme(th, st, md)
  local f = io.open(themePath(), 'w')
  if f then f:write(th .. '|' .. st .. '|' .. md .. '\n'); f:close() end
  if writeTheme(th, st, md) then SKIN:Bang('!Refresh') end
end

function SetTheme(i)
  local th, st, md = cur()
  if not THEMES[i] or THEMES[i] == th then return end
  applyTheme(THEMES[i], st, md)
end

function ToggleStyle()
  local th, st, md = cur()
  applyTheme(th, st == 'sade' and 'pastel' or 'sade', md)
end

function ToggleMode()
  local th, st, md = cur()
  applyTheme(th, st, md == 'koyu' and 'acik' or 'koyu')
end

-- ---------- start ----------
function Initialize()
  -- after a reinstall the skin comes back pink: put the saved colour back
  local f = io.open(themePath(), 'r')
  if f then
    local want = (f:read('*l') or ''):gsub('^\239\187\191', ''):gsub('%s', '')
    f:close()
    local th, st, md = want:match('^(%a+)|?(%a*)|?(%a*)$')
    local cth, cst, cmd = cur()
    th = th or cth
    st = (st == 'sade') and 'sade' or 'pastel'
    md = (md == 'koyu') and 'koyu' or 'acik'
    if PALETTES[st .. '/' .. md .. '/' .. th] and (th ~= cth or st ~= cst or md ~= cmd) and writeTheme(th, st, md) then
      SKIN:Bang('!Refresh')
      return
    end
  end
  if not loadNotes() then
    -- first run: a few friendly notes that show how it works
    notes = {{done = false, t = L('Hello1')}, {done = false, t = L('Hello2')}, {done = true, t = L('Hello3')}}
    saveNotes()
  end
  Draw()
end

local sizeChecked = false
function Update()
  if not sizeChecked then
    sizeChecked = true
    if SizeCheck() then return 0 end
  end
  local now = os.time()
  local dirty = false
  if armed and now - armedAt > 5 then armed = nil; dirty = true end
  if clearArmed and now - clearAt > 5 then clearArmed = false; dirty = true end
  if status ~= '' and now - statusAt > 6 then status = ''; dirty = true end
  if dirty then Draw() end
  return #notes
end

-- ---------- drawing ----------
local TOP = 66
function Draw()
  local collapsed = V('Collapsed') == '1'
  local sade = V('Style') == 'sade'
  local n = #notes
  local doneCount = 0
  for _, nt in ipairs(notes) do if nt.done then doneCount = doneCount + 1 end end
  local open = n - doneCount

  set('CountTxt', n == 0 and L('Empty') or ((L('CountFmt'):gsub('{n}', tostring(open)))))
  set('CollapseTxt', collapsed and '+' or '–')
  set('CollapseTip', collapsed and L('Expand') or L('Collapse'))
  SKIN:Bang(collapsed and '!HideMeterGroup' or '!ShowMeterGroup', 'Body')

  local y = TOP
  for i = 1, MAX do
    local g = 'R' .. i
    local nt = notes[i]
    if collapsed or not nt then
      SKIN:Bang('!HideMeterGroup', g)
    else
      set('N' .. i, nt.t)
      if sade then
        set('H' .. i, nt.done and '✓' or '')
        set('HC' .. i, V('OnAcc'))
        set('BF' .. i, nt.done and V('Fill') or '0,0,0,1')
        set('BS' .. i, nt.done and V('Fill') or V('Mute'))
      else
        set('H' .. i, nt.done and '♥' or '♡')
        set('HC' .. i, nt.done and V('Accent') or V('Mute'))
        set('BF' .. i, '0,0,0,0'); set('BS' .. i, '0,0,0,0')
      end
      set('TC' .. i, nt.done and V('Mute') or V('Ink'))
      set('IS' .. i, nt.done and 'Strikethrough' or ('Weight | ' .. V('W7')))
      set('DX' .. i, armed == i and L('DelArm') or '×')
      set('DC' .. i, armed == i and V('Red') or V('Mute'))
      SKIN:Bang('!ShowMeterGroup', g)
      SKIN:Bang('!UpdateMeter', 'MeterT' .. i)
      local m = SKIN:GetMeter('MeterT' .. i)
      local h = math.max(m and m:GetH() / ZZ() or 18, 18)
      set('RY' .. i, y + 6)
      set('LY' .. i, y + h + 12)
      y = y + h + 12
    end
  end

  if collapsed then
    set('PanelH', 70)
  else
    if n > 0 then y = y + 10 end
    set('AddY', y)
    local full = n >= MAX
    if status ~= '' then
      set('AddTxt', status); set('AddCol', V('Red'))
    elseif full then
      set('AddTxt', L('Full')); set('AddCol', V('Red'))
    else
      set('AddTxt', L('Add')); set('AddCol', V('Mute'))
    end
    set('FootY', y + 42)
    set('ClearTxt', doneCount > 0 and (clearArmed and L('ClearArm') or L('Clear')) or '')
    set('ClearCol', clearArmed and V('Red') or V('Accent'))
    set('PanelH', y + 90)
  end
  for i, th in ipairs(THEMES) do set('Sw' .. i .. 'A', th == V('Theme') and '255' or '0') end
  SizeLabels()
  set('StyGlyph', sade and '✿' or '▢')
  set('ModeGlyph', V('Mode') == 'koyu' and '☀' or '☾')
  SKIN:Bang('!UpdateMeter', '*')
  SKIN:Bang('!Redraw')
end

-- ---------- typing ----------
local function openBox(x, y, w, def)
  local z = ZZ()
  SKIN:Bang('!SetOption', 'MeasureInput', 'X', tostring(math.floor(x * z + 0.5)))
  SKIN:Bang('!SetOption', 'MeasureInput', 'Y', tostring(math.floor(y * z + 0.5)))
  SKIN:Bang('!SetOption', 'MeasureInput', 'W', tostring(math.floor(w * z + 0.5)))
  SKIN:Bang('!SetOption', 'MeasureInput', 'DefaultValue', def)
  SKIN:Bang('!UpdateMeasure', 'MeasureInput')
  SKIN:Bang('!CommandMeasure', 'MeasureInput', 'ExecuteBatch 1')
end

function StartNew()
  armed = nil
  if #notes >= MAX then status = L('Full'); statusAt = os.time(); Draw(); return end
  editIdx = 0
  openBox(16, tonumber(V('AddY')) + 3, 268, '')
end

function StartEdit(i)
  if not notes[i] then return end
  armed = nil
  editIdx = i
  openBox(36, tonumber(V('RY' .. i)) - 3, 232, notes[i].t)
end

function Commit()
  local t = flat(V('NewText'))
  if editIdx == 0 then
    if t ~= '' and #notes < MAX then notes[#notes + 1] = {done = false, t = t} end
  elseif notes[editIdx] then
    -- emptying a note's text removes it
    if t == '' then table.remove(notes, editIdx) else notes[editIdx].t = t end
  end
  editIdx = 0
  saveNotes()
  Draw()
end

-- ---------- note buttons ----------
function ToggleDone(i)
  if not notes[i] then return end
  notes[i].done = not notes[i].done
  armed = nil
  saveNotes()
  Draw()
end

function Del(i)
  if not notes[i] then return end
  if armed ~= i then
    armed = i; armedAt = os.time()
    Draw()
    return
  end
  armed = nil
  table.remove(notes, i)
  saveNotes()
  Draw()
end

function ClearDone()
  if not clearArmed then
    clearArmed = true; clearAt = os.time()
    Draw()
    return
  end
  clearArmed = false
  for i = #notes, 1, -1 do if notes[i].done then table.remove(notes, i) end end
  saveNotes()
  Draw()
end

function ToggleCollapse()
  local c = V('Collapsed') == '1' and '0' or '1'
  SKIN:Bang('!WriteKeyValue', 'Variables', 'Collapsed', c, V('@') .. 'Variables.inc')
  set('Collapsed', c)
  armed = nil
  Draw()
end

function ToggleLang()
  local l = V('Lang') == 'en' and 'tr' or 'en'
  SKIN:Bang('!WriteKeyValue', 'Variables', 'Lang', l, V('@') .. 'Variables.inc')
  SKIN:Bang('!Refresh')
end

-- ---------- boyut (%100 / %125 / %150) ----------
-- Her boyut ayri bir .ini dosyasi (Ad.ini, Ad-125.ini, Ad-150.ini): her sey o boyutta cizildigi icin bulanmaz.
local function sizeKey()
  local s = SKIN:GetVariable('Size') or ''
  if s ~= '125' and s ~= '150' then s = '100' end
  return s
end
local function sizeFile(s)
  local base = (SKIN:GetVariable('CURRENTFILE') or ''):gsub('%-1[25][05]%.ini$', ''):gsub('%.ini$', '')
  return base .. (s == '100' and '' or '-' .. s) .. '.ini'
end
function SetSize(s, back)
  if s ~= '100' and s ~= '125' and s ~= '150' then return end
  SKIN:Bang('!WriteKeyValue', 'Variables', 'Size', s, SKIN:GetVariable('@') .. 'Variables.inc')
  if s == (SKIN:GetVariable('MySize') or '100') then return end
  if back then SKIN:Bang('!WriteKeyValue', 'Variables', 'StartView', back, SKIN:GetVariable('@') .. 'Variables.inc') end
  SKIN:Bang('!ActivateConfig', SKIN:GetVariable('CURRENTCONFIG'), sizeFile(s))
end
-- guncellemeden sonra Rainmeter %100 dosyasini acar: kayitli boyuta geri don
-- ilk kurulumda boyutu Windows ekran olcegine gore sec (sonra Ayarlar > Boyut'tan degisir)
local function autoSize()
  local d = SKIN:GetMeasure('MeasureSzDpi')
  local a = SKIN:GetMeasure('MeasureSzAware')
  if not d or not a then return '100' end
  SKIN:Bang('!UpdateMeasure', 'MeasureSzDpi')
  SKIN:Bang('!UpdateMeasure', 'MeasureSzAware')
  -- Rainmeter keskin modda degilse Windows zaten buyutuyor: %100 kalsin
  if not (a:GetStringValue() or ''):upper():find('HIGHDPIAWARE', 1, true) then return '100' end
  local dpi = tonumber(d:GetStringValue()) or d:GetValue() or 96
  if dpi >= 138 then return '150' elseif dpi >= 114 then return '125' end
  return '100'
end
function SizeCheck()
  if (SKIN:GetVariable('Size') or '') == '' then
    local s = autoSize()
    SKIN:Bang('!SetVariable', 'Size', s)
    SKIN:Bang('!WriteKeyValue', 'Variables', 'Size', s, SKIN:GetVariable('@') .. 'Variables.inc')
  end
  if sizeKey() ~= (SKIN:GetVariable('MySize') or '100') then
    SKIN:Bang('!ActivateConfig', SKIN:GetVariable('CURRENTCONFIG'), sizeFile(sizeKey()))
    return true
  end
  FixInputs()
  return false
end
-- keskin modda (yuksek DPI) Windows yazi kutusunun harflerini bir kez daha buyutuyor; boyut tam sayi olmali, kesirliyse yazi hic gorunmuyor
function FixInputs()
  local list = SKIN:GetVariable('InFonts') or ''
  if list == '' then return end
  local a = SKIN:GetMeasure('MeasureSzAware')
  local d = SKIN:GetMeasure('MeasureSzDpi')
  if not a or not d then return end
  SKIN:Bang('!UpdateMeasure', 'MeasureSzDpi')
  SKIN:Bang('!UpdateMeasure', 'MeasureSzAware')
  if not (a:GetStringValue() or ''):upper():find('HIGHDPIAWARE', 1, true) then return end
  local f = (tonumber(d:GetStringValue()) or d:GetValue() or 96) / 96
  if f <= 1.01 then return end
  for name, fs in list:gmatch('([^:|]+):([0-9.]+)') do
    SKIN:Bang('!SetOption', name, 'FontSize', tostring(math.max(6, math.floor(tonumber(fs) / f + 0.5))))
    SKIN:Bang('!UpdateMeasure', name)
  end
end
function SizeLabels()
  local k = sizeKey()
  for _, s in ipairs({'100', '125', '150'}) do
    SKIN:Bang('!SetVariable', 'Sz' .. s, (k == s and '\226\156\147 ' or '') .. '%' .. s)
  end
  SKIN:Bang('!SetVariable', 'SzNow', '%' .. k)
end
-- Lua'nin dogrudan piksel verdigi yerler icin olcek
function ZZ() return tonumber(SKIN:GetVariable('Z')) or 1 end
function CycleSize()
  local nxt = {['100'] = '125', ['125'] = '150', ['150'] = '100'}
  SetSize(nxt[sizeKey()])
end
