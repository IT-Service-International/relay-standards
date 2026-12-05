-- Keep literal commands and ASCII examples left-to-right inside the Arabic document.
function CodeBlock(block)
  return {pandoc.RawBlock('latex','\\begin{otherlanguage}{english}'),block,pandoc.RawBlock('latex','\\end{otherlanguage}')}
end
