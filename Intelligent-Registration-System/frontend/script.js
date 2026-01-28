const form = document.getElementById("regForm");
const submitBtn = document.getElementById("submitBtn");

const disposableDomains = ["tempmail.com", "mailinator.com"];

const countryStateCity = {
  USA: { California: ["Los Angeles", "San Diego"], Texas: ["Dallas", "Austin"] },
  India: { Karnataka: ["Bangalore"], Maharashtra: ["Mumbai"] }
};

const countrySelect = document.getElementById("country");
const stateSelect = document.getElementById("state");
const citySelect = document.getElementById("city");

for (let c in countryStateCity) {
  countrySelect.innerHTML += `<option value="${c}">${c}</option>`;
}

countrySelect.addEventListener("change", () => {
  stateSelect.innerHTML = "";
  citySelect.innerHTML = "";
  for (let s in countryStateCity[countrySelect.value]) {
    stateSelect.innerHTML += `<option value="${s}">${s}</option>`;
  }
});

stateSelect.addEventListener("change", () => {
  citySelect.innerHTML = "";
  countryStateCity[countrySelect.value][stateSelect.value].forEach(city => {
    citySelect.innerHTML += `<option>${city}</option>`;
  });
});

document.getElementById("password").addEventListener("input", e => {
  const val = e.target.value;
  const meter = document.getElementById("strengthMeter");
  if (val.length < 6) meter.style.background = "red";
  else if (val.match(/[A-Z]/) && val.match(/[0-9]/)) meter.style.background = "green";
  else meter.style.background = "orange";
});

form.addEventListener("input", validateForm);

function validateForm() {
  let valid = true;
  const requiredFields = ["firstName", "lastName", "email", "phone", "password", "confirmPassword"];

  requiredFields.forEach(id => {
    const el = document.getElementById(id);
    if (!el.value.trim()) {
      el.classList.add("invalid");
      valid = false;
    } else el.classList.remove("invalid");
  });

  const email = document.getElementById("email").value;
  if (disposableDomains.some(d => email.includes(d))) valid = false;

  if (document.getElementById("password").value !== document.getElementById("confirmPassword").value)
    valid = false;

  if (!document.getElementById("terms").checked) valid = false;

  submitBtn.disabled = !valid;
}

form.addEventListener("submit", e => {
  e.preventDefault();
  document.getElementById("successMsg").innerText = "Registration Successful!";
  form.reset();
  submitBtn.disabled = true;
});
