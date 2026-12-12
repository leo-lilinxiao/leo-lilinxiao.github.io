// create element for copy button in code blocks
var codeBlocks = document.querySelectorAll("pre");
codeBlocks.forEach(function (codeBlock) {
  if (
    (codeBlock.querySelector("pre:not(.lineno)") || codeBlock.querySelector("code")) &&
    codeBlock.querySelector("code:not(.language-chartjs)") &&
    codeBlock.querySelector("code:not(.language-diff2html)") &&
    codeBlock.querySelector("code:not(.language-echarts)") &&
    codeBlock.querySelector("code:not(.language-geojson)") &&
    codeBlock.querySelector("code:not(.language-mermaid)") &&
    codeBlock.querySelector("code:not(.language-plotly)") &&
    codeBlock.querySelector("code:not(.language-vega_lite)")
  ) {
    const isCitation = codeBlock.closest(".bibtex");
    const label = isCitation ? "Copy BibTeX" : "Copy code";
    const copyButton = document.createElement("button");
    copyButton.className = "copy";
    copyButton.type = "button";
    copyButton.textContent = label;
    copyButton.setAttribute("aria-live", "polite");

    let resetLabel;
    copyButton.addEventListener("click", async () => {
      clearTimeout(resetLabel);
      // Line-numbered snippets store the source in a separate pre.
      const source = codeBlock.querySelector("pre:not(.lineno)") || codeBlock.querySelector("code");
      try {
        await navigator.clipboard.writeText(source.textContent.trim());
        copyButton.textContent = "Copied";
      } catch (error) {
        console.error("Clipboard write failed", codeBlock.closest("[id]")?.id, error);
        copyButton.textContent = "Copy failed. Select the text to copy it.";
      }
      resetLabel = setTimeout(() => { copyButton.textContent = label; }, 3000);
    });

    const wrapper = document.createElement("div");
    wrapper.className = "code-display-wrapper";
    codeBlock.replaceWith(wrapper);
    wrapper.append(copyButton, codeBlock);
  }
});
