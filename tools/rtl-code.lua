-- Explicit LTR text avoids Babel commands leaking through verbatim environments.
local function escape(text)
  local map = {['\\']='\\textbackslash{}',['{']='\\{',['}']='\\}',['#']='\\#',['$']='\\$',['%']='\\%',['&']='\\&',['_']='\\_',['^']='\\textasciicircum{}',['~']='\\textasciitilde{}'}
  return text:gsub('[\\{}#$%%&_^~]',map)
end
function CodeBlock(block)
  local lines = {}
  for line in (block.text .. '\n'):gmatch('(.-)\n') do
    table.insert(lines, line == '' and '\\medskip' or ('\\noindent\\mbox{\\ttfamily ' .. escape(line) .. '}\\par'))
  end
  return pandoc.RawBlock('latex', '\\begin{otherlanguage}{english}\n\\begin{flushleft}\n' .. table.concat(lines,'\n') .. '\n\\end{flushleft}\n\\end{otherlanguage}')
end
function Code(code)
  return pandoc.RawInline('latex','\\foreignlanguage{english}{\\texttt{' .. escape(code.text) .. '}}')
end
