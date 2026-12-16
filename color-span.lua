-- Colors [text]{color="#1f77b4"} in both HTML and PDF, so index.qmd needs no per-format copies.
function Span(el)
  local color = el.attributes.color
  if not color then return nil end
  el.attributes.color = nil
  if quarto.doc.is_format("latex") then
    local open = pandoc.RawInline("latex", "\\textcolor[HTML]{" .. color:gsub("^#", "") .. "}{")
    return { open, pandoc.Span(el.content), pandoc.RawInline("latex", "}") }
  end
  el.attributes.style = "color: " .. color .. ";"
  return el
end
