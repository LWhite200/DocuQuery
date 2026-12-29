# ============================================================
# DOCUQUERY - PROJECT STRUCTURE GENERATOR
# Creates all folders and starter files.
# Does NOT overwrite files that already exist.
# ============================================================

$ProjectName = "docuquery"

# Create the root project folder
New-Item -ItemType Directory -Force -Path $ProjectName | Out-Null

# Define all required directories
$folders = @(
    "$ProjectName/backend/app/services",
    "$ProjectName/frontend/src"
)

foreach ($folder in $folders) {
    New-Item -ItemType Directory -Force -Path $folder | Out-Null
}

# Define all required files
$files = @(
    "$ProjectName/backend/app/__init__.py",
    "$ProjectName/backend/app/main.py",
    "$ProjectName/backend/app/config.py",
    "$ProjectName/backend/app/database.py",
    "$ProjectName/backend/app/models.py",
    "$ProjectName/backend/app/schemas.py",

    "$ProjectName/backend/app/services/__init__.py",
    "$ProjectName/backend/app/services/document_parser.py",
    "$ProjectName/backend/app/services/chunker.py",
    "$ProjectName/backend/app/services/embeddings.py",
    "$ProjectName/backend/app/services/document_storage.py",
    "$ProjectName/backend/app/services/retrieval.py",
    "$ProjectName/backend/app/services/answer.py",
    "$ProjectName/backend/app/services/citations.py",
    "$ProjectName/backend/app/services/retry.py",

    "$ProjectName/backend/eval.py",
    "$ProjectName/backend/eval_questions.json",
    "$ProjectName/backend/requirements.txt",
    "$ProjectName/backend/.env",
    "$ProjectName/backend/.env.example",

    "$ProjectName/frontend/src/App.jsx",
    "$ProjectName/frontend/src/App.css",
    "$ProjectName/frontend/src/main.jsx",

    "$ProjectName/.gitignore",
    "$ProjectName/README.md"
)

# Create empty files without overwriting existing ones
foreach ($file in $files) {
    if (-not (Test-Path $file)) {
        New-Item -ItemType File -Path $file | Out-Null
    }
}

Write-Host ""
Write-Host "====================================" -ForegroundColor Green
Write-Host " DocuQuery structure created!" -ForegroundColor Green
Write-Host "====================================" -ForegroundColor Green
Write-Host ""
Write-Host "Project location: $((Resolve-Path $ProjectName).Path)"
Write-Host ""
Write-Host "Next: Open the docuquery folder in VS Code."
