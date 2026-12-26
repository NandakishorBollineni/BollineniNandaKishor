# Copyright (c) 2026 Bollineni Nanda Kishor. All rights reserved.
# No permission is granted to copy, modify, distribute or use this file, in
# whole or in part, without prior written permission from the copyright holder.
# Contact: kishorboll2004@gmail.com

import sys

pdf_content = b"%PDF-1.4\n1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>\nendobj\n4 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>\nendobj\n5 0 obj\n<< /Length 55 >>\nstream\nBT\n/F1 24 Tf\n100 700 Td\n(Bollineni Nanda Kishor - Resume) Tj\nET\nendstream\nendobj\nxref\n0 6\n0000000000 65535 f \n0000000009 00000 n \n0000000058 00000 n \n0000000115 00000 n \n0000000219 00000 n \n0000000307 00000 n \ntrailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n408\n%%EOF"

with open("c:/Users/kisho/Desktop/profilewebsite/Bollineni_Nanda_Kishor_Resume.pdf", "wb") as f:
    f.write(pdf_content)

print("PDF created successfully!")
