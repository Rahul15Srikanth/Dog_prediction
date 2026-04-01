document.getElementById('uploadForm').addEventListener('submit', async function (e) {
    e.preventDefault();

    const dogImage = document.getElementById('dogImage').files[0];
    const aadhaarImage = document.getElementById('aadhaarImage').files[0];

    if (!dogImage || !aadhaarImage) {
        showError("Please upload both images.");
        return;
    }

    const formData = new FormData();
    formData.append('dog_image', dogImage);
    formData.append('aadhaar_image', aadhaarImage);

    // UI Updates
    document.getElementById('uploadCard').classList.add('d-none');
    document.getElementById('loadingSpinner').classList.remove('d-none');
    document.getElementById('errorBox').classList.add('d-none');
    document.getElementById('resultsDashboard').classList.add('d-none');

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "An unknown error occurred");
        }

        // Populate Data
        document.getElementById('resDogImg').src = data.dog_image_url;
        document.getElementById('resBreed').textContent = data.breed;

        // Vaccines
        const vaccineList = document.getElementById('vaccineList');
        vaccineList.innerHTML = '';
        data.vaccines.forEach((vac, index) => {
            const div = document.createElement('div');
            div.className = 'form-check mb-2';
            div.innerHTML = `
                <input class="form-check-input vaccine-checkbox" type="checkbox" id="vac${index}">
                <label class="form-check-label fs-5" for="vac${index}">
                    ${vac}
                </label>
            `;
            vaccineList.appendChild(div);

            // Add listener to checkboxes to control warning
            div.querySelector('input').addEventListener('change', checkVaccineWarning);
        });

        // Initialize Warning
        checkVaccineWarning();

        // Owner Data
        document.getElementById('resOwnerName').textContent = data.owner.name;
        document.getElementById('resOwnerGender').textContent = data.owner.gender;
        document.getElementById('resAddress').textContent = data.owner.address;
        document.getElementById('resMapLink').href = data.owner.map_link;

        // Show Results
        document.getElementById('loadingSpinner').classList.add('d-none');
        document.getElementById('resultsDashboard').classList.remove('d-none');

    } catch (err) {
        document.getElementById('loadingSpinner').classList.add('d-none');
        showError(err.message);
        document.getElementById('uploadCard').classList.remove('d-none');
    }
});

function checkVaccineWarning() {
    const checkboxes = document.querySelectorAll('.vaccine-checkbox');
    let allChecked = true;
    checkboxes.forEach(cb => {
        if (!cb.checked) {
            allChecked = false;
        }
    });

    const warning = document.getElementById('vaccineWarning');
    if (allChecked && checkboxes.length > 0) {
        warning.classList.add('d-none');
    } else {
        warning.classList.remove('d-none');
    }
}

function showError(msg) {
    const eb = document.getElementById('errorBox');
    eb.textContent = msg;
    eb.classList.remove('d-none');
}
