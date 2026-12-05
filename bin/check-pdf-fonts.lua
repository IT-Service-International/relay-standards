-- Verify font resources of RELAY-generated PDF pages and nested Form XObjects.
local path = arg[1]
if not path then io.stderr:write("Usage: texlua check-pdf-fonts.lua file.pdf\n"); os.exit(2) end
local doc = pdfe.open(path)
if not doc then io.stderr:write("Cannot read PDF\n"); os.exit(2) end
local ok, count = true, 0
local seen = {}
local function fonts(resources, depth)
  if not resources then return end
  if depth > 20 then ok=false; return end
  local f = pdfe.getdictionary(resources,"Font")
  if f then
    for key in pairs(pdfe.dictionarytotable(f)) do
      local font = pdfe.getdictionary(f,key)
      if not font then
        ok=false
      else
        local base = pdfe.getname(font,"BaseFont") or key
        local subtype = pdfe.getname(font,"Subtype")
        if subtype == "Type0" then
          local a = pdfe.getarray(font,"DescendantFonts")
          font = a and pdfe.getdictionary(a,0)
        end
        local desc = font and pdfe.getdictionary(font,"FontDescriptor")
        local embedded = desc and (pdfe.getstream(desc,"FontFile") or pdfe.getstream(desc,"FontFile2") or pdfe.getstream(desc,"FontFile3"))
        local status = embedded and "YES" or "NO"
        if not embedded then ok=false end
        local label=base.." | embedded="..status
        if not seen[label] then print(label); seen[label]=true; count=count+1 end
      end
    end
  end
  local x = pdfe.getdictionary(resources,"XObject")
  if x then
    for key in pairs(pdfe.dictionarytotable(x)) do
      local stream,d = pdfe.getstream(x,key)
      if d and pdfe.getname(d,"Subtype") == "Form" then fonts(pdfe.getdictionary(d,"Resources"),depth+1) end
    end
  end
end
for i=1,pdfe.getnofpages(doc) do
  local page=pdfe.getpage(doc,i)
  local r=pdfe.getdictionary(page,"Resources")
  if not r then ok=false; io.stderr:write("No direct page resources; manual audit required\n") end
  fonts(r,0)
end
pdfe.close(doc)
if count==0 then ok=false; io.stderr:write("No font resources found; manual audit required\n") end
if not ok then os.exit(1) end
print("[OK] Embedded font resources verified")
