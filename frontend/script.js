document.getElementById('generateBtn').addEventListener('click', async () => {
    const clientImage = document.getElementById('clientImage').files[0];
    const hairType = document.getElementById('hairType').value;
    const promptTemplate = document.getElementById('promptTemplate').value;
    const imageGallery = document.getElementById('imageGallery');

    if (!clientImage || !hairType || !promptTemplate) {
        alert('Please fill out all fields and upload an image.');
        return;
    }

    const formData = new FormData();
    formData.append('client_image', clientImage);
    formData.append('hair_type', hairType);
    formData.append('prompt_template', promptTemplate);

    try {
        const response = await fetch('http://localhost:8000/generate-hairstyles', {
            method: 'POST',
            body: formData,
        });

        if (!response.ok) {
            throw new Error('Failed to generate hairstyles.');
        }

        const data = await response.json();
        imageGallery.innerHTML = ''; // Clear previous images

        if (data.generated_images && data.generated_images.length > 0) {
            data.generated_images.forEach(imageUrl => {
                const img = document.createElement('img');
                img.src = imageUrl;
                imageGallery.appendChild(img);
            });
        } else {
            imageGallery.innerHTML = '<p>No images were generated. Please try again.</p>';
        }
    } catch (error) {
        console.error('Error:', error);
        imageGallery.innerHTML = `<p>Error: ${error.message}</p>`;
    }
});
