<!DOCTYPE html>
<html>
<head>
    <title>BrandCraft AI</title>
    <link rel="stylesheet" href="/static/style.css">
</head>
<body>

    <h1>BrandCraft : Generative AI–Powered Branding</h1>

    <form id="brandForm">
        <input type="text" name="brand_name" placeholder="Enter Brand Name" required>
        <input type="text" name="industry" placeholder="Enter Industry" required>
        <button type="submit">Generate Brand</button>
    </form>

    <div id="result"></div>

<script>
document.getElementById("brandForm").addEventListener("submit", async function(e){
    e.preventDefault();
    
    let formData = new FormData(this);

    let response = await fetch("/generate", {
        method: "POST",
        body: formData
    });

    let data = await response.json();

    document.getElementById("result").innerHTML = `
        <h2>${data.brand_name}</h2>
        <p><strong>Slogan:</strong> ${data.slogan}</p>
        <p><strong>Description:</strong> ${data.description}</p>
    `;
});
</script>

</body>
</html>