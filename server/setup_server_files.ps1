# PowerShell script to create server file structure
# Run this script from the server directory to set up the server_files directory

Write-Host "Creating server file structure..." -ForegroundColor Green

# Create main directory in the server folder
New-Item -ItemType Directory -Force -Path "server_files" | Out-Null

# Create subject directories
$subjects = @("21CSC210J", "21CSC202J", "21CSC203P", "21CSC201T", "21MAB210T", "21DSC210P", "21LEM201T")

foreach ($subject in $subjects) {
    $subjectPath = "server_files\$subject"
    New-Item -ItemType Directory -Force -Path $subjectPath | Out-Null
    Write-Host "Created directory: $subjectPath" -ForegroundColor Yellow
}

Write-Host "`nDirectory structure created successfully!" -ForegroundColor Green
Write-Host "`nSubject folders created:" -ForegroundColor Cyan
Write-Host "  21CSC210J" -ForegroundColor White
Write-Host "  21CSC202J" -ForegroundColor White
Write-Host "  21CSC203P" -ForegroundColor White
Write-Host "  21CSC201T" -ForegroundColor White
Write-Host "  21MAB210T" -ForegroundColor White
Write-Host "  21DSC210P" -ForegroundColor White
Write-Host "  21LEM201T" -ForegroundColor White
Write-Host "`nNext steps:" -ForegroundColor Cyan
Write-Host "1. Add PDF files to the subject directories" -ForegroundColor White
Write-Host "   - syllabus.pdf" -ForegroundColor Gray
Write-Host "   - notes_unit1.pdf" -ForegroundColor Gray
Write-Host "   - notes_unit2.pdf" -ForegroundColor Gray
Write-Host "   - notes_unit3.pdf" -ForegroundColor Gray
Write-Host "   - notes_unit4.pdf" -ForegroundColor Gray
Write-Host "   - notes_unit5.pdf" -ForegroundColor Gray
Write-Host "`n2. For testing, you can create dummy PDF files:" -ForegroundColor White
Write-Host "   New-Item -ItemType File -Path 'server_files\Subject1\syllabus.pdf'" -ForegroundColor Gray
Write-Host "`n3. Or copy existing PDF files to these directories" -ForegroundColor White

# Optional: Create dummy PDF files for testing
$createDummy = Read-Host "`nDo you want to create empty PDF files for testing? (y/n)"

if ($createDummy -eq "y") {
    $pdfFiles = @("syllabus.pdf", "notes_unit1.pdf", "notes_unit2.pdf", 
                  "notes_unit3.pdf", "notes_unit4.pdf", "notes_unit5.pdf")
    
    foreach ($subject in $subjects) {
        foreach ($pdf in $pdfFiles) {
            $filePath = "server_files\$subject\$pdf"
            # Create a minimal PDF structure (not a valid PDF, but will work for testing transfer)
            "%PDF-1.4`n1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj 2 0 obj<</Type/Pages/Count 0/Kids[]>>endobj xref 0 3 trailer<</Size 3/Root 1 0 R>>startxref 103 %%EOF" | 
                Out-File -FilePath $filePath -Encoding ASCII
            Write-Host "Created: $filePath" -ForegroundColor Green
        }
    }
    Write-Host "`nDummy PDF files created! You can now test the server." -ForegroundColor Green
    Write-Host "Remember to rename the folders to your actual subject codes!" -ForegroundColor Yellow
}

Write-Host "`nSetup complete!" -ForegroundColor Green
