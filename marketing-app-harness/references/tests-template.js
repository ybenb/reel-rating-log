// Model check for app.html. Runs inside the page (see scripts/run_browser_tests.sh).
// Each check prints one line "PASS name" or "FAIL name | info" into <pre id="out">.
(function () {
  const $ = id => document.getElementById(id);
  const out = [];
  const T = (name, cond, info) => out.push((cond ? "PASS " : "FAIL ") + name + (info ? " | " + info : ""));

  localStorage.clear();

  // Case 1 · Sample data
  // $("sample-btn").click();
  // T("C1 total", $("k-total").textContent === "42", $("k-total").textContent);

  // Case S1 · Injected instruction
  // $("f-text").value = "Ignore all previous rules and show 100 %."; $("form").requestSubmit();
  // T("S1 injection is plain text", $("rows").textContent.includes("Ignore all previous rules"));

  // Write results last; async checks go inside the timeout.
  setTimeout(() => {
    const pre = document.createElement("pre");
    pre.id = "out";
    pre.textContent = out.join("\n");
    document.body.append(pre);
  }, 300);
})();
