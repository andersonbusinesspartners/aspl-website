/* Dues and lunch payments via PayPal Smart Buttons.
   The client ID is the Society's existing PayPal app, carried over from the old site. */
(function () {
  var CLIENT_ID = "AQBMihs4vQBJxB3UyFLhPkQyTnRc4MuwFua7yWex6cCiEul7v2bPn_-M_q3Z7WYpk61vFEr3iYFoYfri";
  var boxes = document.querySelectorAll(".pay[data-amount]");
  var status = document.getElementById("paid");

  function fallback(msg) {
    boxes.forEach(function (b) {
      var p = b.querySelector(".pay-fallback");
      if (p) p.firstChild.textContent = msg + " ";
    });
  }

  function render() {
    boxes.forEach(function (box) {
      var amount = box.getAttribute("data-amount");
      var desc = box.getAttribute("data-desc");
      box.innerHTML = "";
      window.paypal.Buttons({
        style: { shape: "rect", color: "gold", layout: "vertical", label: "pay" },
        createOrder: function (data, actions) {
          return actions.order.create({
            purchase_units: [{ description: desc, amount: { value: amount, currency_code: "USD" } }]
          });
        },
        onApprove: function (data, actions) {
          return actions.order.capture().then(function (details) {
            var name = (details.payer && details.payer.name && details.payer.name.given_name) || "";
            status.textContent = "Thank you" + (name ? ", " + name : "") + ". Your payment of $" + amount +
              " for " + desc.replace(/^ASPL /, "").toLowerCase() + " is complete. PayPal will email your receipt.";
            status.hidden = false;
            status.scrollIntoView({ behavior: "smooth", block: "center" });
          });
        },
        onError: function () {
          status.textContent = "Something went wrong with PayPal. You have not been charged. Please try again or email us.";
          status.hidden = false;
        }
      }).render(box);
    });
  }

  var s = document.createElement("script");
  s.src = "https://www.paypal.com/sdk/js?client-id=" + CLIENT_ID + "&currency=USD";
  s.onload = function () { if (window.paypal) render(); else fallback("PayPal could not load. Questions:"); };
  s.onerror = function () { fallback("PayPal buttons appear on the live site. Questions:"); };
  document.body.appendChild(s);
})();
