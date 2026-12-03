-- Ajusta links relativos dos arquivos de caso incluídos (sem tocar no texto):
--   NNN-nome.md[#a]            -> página do caso no site
--   case-file/NNN-nome.md      -> idem (links de CORRECTIONS.md)
--   ../tools|data|analysis|journal|IDEAS.md|README.md -> GitHub (blob/tree em main)
local GH = "https://github.com/Phuderoso/kryptos-case-files/blob/main/"
local GHT = "https://github.com/Phuderoso/kryptos-case-files/tree/main/"

local function in_cases()
  local f = PANDOC_STATE.input_files and PANDOC_STATE.input_files[1] or ""
  return f:match("^cases/") ~= nil or f:match("/cases/") ~= nil
end

function Link(el)
  local t = el.target
  if t:match("^[a-z]+:") or t:match("^#") or t:match("^mailto:") then return nil end
  local path, anchor = t:match("^([^#]*)(#?.*)$")
  local up = path:match("^%.%./(.*)$")
  local case = path:match("^case%-file/(.+)%.md$") or up and up:match("^case%-file/(.+)%.md$")
  if not case and not up then case = path:match("^([^/]+)%.md$") end
  if case then
    el.target = (in_cases() and "" or "cases/") .. case .. ".html" .. anchor
    return el
  end
  if up then
    if up:match("/$") or not up:match("%.[A-Za-z0-9]+$") then
      el.target = GHT .. up .. anchor
    else
      el.target = GH .. up .. anchor
    end
    return el
  end
  return nil
end
