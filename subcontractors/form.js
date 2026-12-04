(function () {
  var form = document.getElementById("sub-form");
  if (!form) return;

  var errorBox = document.getElementById("sub-error");
  var submitBtn = document.getElementById("sub-submit");
  var MAX_BYTES = 10 * 1024 * 1024;

  function showError(msg, focusEl) {
    errorBox.textContent = msg;
    errorBox.hidden = false;
    if (focusEl && focusEl.scrollIntoView) focusEl.scrollIntoView({ behavior: "smooth", block: "center" });
  }

  // Reply-To: copy the primary contact email so replies go to the applicant.
  var contactEmail = form.elements["Contact - Email"];
  var replyTo = document.getElementById("f-replyto");
  function syncReply() { if (contactEmail && replyTo) replyTo.value = contactEmail.value; }
  if (contactEmail) {
    contactEmail.addEventListener("input", syncReply);
    contactEmail.addEventListener("change", syncReply);
  }

  // "License not required" toggle dims the license fields.
  var notReq = form.elements["License - Not required for my trade"];
  var licBox = form.querySelector(".license-fields");
  function syncLicense() {
    if (!notReq || !licBox) return;
    licBox.classList.toggle("is-muted", notReq.checked);
  }
  if (notReq) notReq.addEventListener("change", syncLicense);

  form.addEventListener("submit", function (event) {
    errorBox.hidden = true;
    var groups = form.querySelectorAll("fieldset.check-group[data-group]");
    var firstBad = null;

    Array.prototype.forEach.call(groups, function (fs) {
      var err = fs.querySelector(".group-error");
      var any = fs.querySelector("input:checked");
      var bad = fs.hasAttribute("data-required-group") && !any;
      if (err) err.hidden = !bad;
      if (bad && !firstBad) firstBad = fs;
    });

    if (firstBad) {
      event.preventDefault();
      showError("Please complete the highlighted section: choose at least one option.", firstBad);
      return;
    }

    var total = 0;
    Array.prototype.forEach.call(form.querySelectorAll('input[type="file"]'), function (f) {
      Array.prototype.forEach.call(f.files || [], function (file) { total += file.size; });
    });
    if (total > MAX_BYTES) {
      event.preventDefault();
      showError("Your files total more than 10 MB. Please remove some, or skip uploads and email the documents to info@myhighlandbuild.com after we review your application.");
      return;
    }

    syncReply();

    // Combine each checkbox group into one readable line for the emailed table.
    Array.prototype.forEach.call(groups, function (fs) {
      var boxes = fs.querySelectorAll('input[type="checkbox"]');
      var vals = [];
      Array.prototype.forEach.call(boxes, function (b) { if (b.checked) vals.push(b.value); });
      var hidden = document.createElement("input");
      hidden.type = "hidden";
      hidden.name = fs.getAttribute("data-group");
      hidden.value = vals.join(", ");
      form.appendChild(hidden);
      Array.prototype.forEach.call(boxes, function (b) { b.disabled = true; });
    });

    if (submitBtn) {
      submitBtn.disabled = true;
      submitBtn.textContent = "Sending...";
    }
  });

  // If the visitor comes back with the browser Back button, restore the form.
  window.addEventListener("pageshow", function (event) {
    if (!event.persisted) return;
    Array.prototype.forEach.call(form.querySelectorAll('input[type="checkbox"]'), function (b) { b.disabled = false; });
    Array.prototype.forEach.call(form.querySelectorAll('input[type="hidden"][name="Trades performed"], input[type="hidden"][name="Work area - States"]'), function (h) { h.remove(); });
    if (submitBtn) { submitBtn.disabled = false; submitBtn.textContent = "Submit application"; }
  });
})();
