let currentStep = 0;
const steps = document.querySelectorAll('.wizard-step');

document.getElementById('nextBtn').addEventListener('click', () => {
  if (!validateStep(currentStep)) return;
  steps[currentStep].classList.remove('active');
  currentStep++;
  steps[currentStep].classList.add('active');
  updateNavButtons();
});

document.getElementById('prevBtn').addEventListener('click', () => {
  steps[currentStep].classList.remove('active');
  currentStep--;
  steps[currentStep].classList.add('active');
  updateNavButtons();
});

function updateNavButtons() {
  document.getElementById('prevBtn').style.display = currentStep === 0 ? 'none' : 'inline-block';
  document.getElementById('nextBtn').textContent = currentStep === steps.length - 1 ? 'Finish' : 'Next';
}

function validateStep(step) {
  // Step 1: Roles max 3
  if(step === 0){
    const checkedRoles = document.querySelectorAll('input[name="role"]:checked');
    if(checkedRoles.length === 0){
      alert("Please select at least 1 role (max 3)");
      return false;
    }
    if(checkedRoles.length > 3){
      alert("Maximum 3 roles allowed");
      return false;
    }
  }
  
  // Step 2: About Me
  if(step === 1){
    const about = document.getElementById('about').value.trim();
    if(!about){
      alert("Please fill the About Me section");
      return false;
    }
  }

  // Step 3: Education
  if(step === 2){
    const educationEntries = document.querySelectorAll('.education-entry');
    if(educationEntries.length === 0){
      alert("Please add at least one Education entry");
      return false;
    }
    for(const entry of educationEntries){
      const inputs = entry.querySelectorAll('input');
      for(const input of inputs){
        if(!input.value.trim()){
          input.classList.add('input-error');
          alert("Please fill all education fields");
          return false;
        } else {
          input.classList.remove('input-error');
        }
      }
    }
  }

  return true;
}

// Education functions
function addEducation(){
  const list = document.getElementById('education-list');
  if(list.children.length >= 3){
    alert("Maximum 3 education entries allowed");
    return;
  }
  
  const div = document.createElement('div');
  div.classList.add('education-entry', 'space-y-2', 'border', 'p-4', 'rounded', 'bg-gray-50');
  div.innerHTML = `
    <input type="text" placeholder="Degree" class="w-full border p-2 rounded">
    <input type="text" placeholder="Branch" class="w-full border p-2 rounded">
    <input type="text" placeholder="College Name" class="w-full border p-2 rounded">
    <input type="text" placeholder="University Name" class="w-full border p-2 rounded">
    <div class="flex gap-2">
      <input type="month" placeholder="Start" class="border p-2 rounded w-1/2">
      <input type="month" placeholder="End" class="border p-2 rounded w-1/2">
    </div>
    <input type="text" placeholder="CGPA / Percentage" class="w-full border p-2 rounded">
    <button type="button" onclick="removeEducation(this)" class="px-2 py-1 bg-red-500 text-white rounded mt-1">Remove</button>
  `;
  list.appendChild(div);
}

function removeEducation(btn){
  btn.parentElement.remove();
}

// Save / Generate functions (placeholders)
function saveFresherData(){ alert("Saved!"); }
function generatePortfolioLink(){ alert("Portfolio Link Generated!"); }
