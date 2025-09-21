# Generate private and public key
openssl genrsa -out private.pem 2048
openssl rsa -in private.pem -pubout -out public.pem

# Sign the file
openssl dgst -sha256 -sign private.pem -out signature.bin test_inputs/sample.txt

# Verify the signature
openssl dgst -sha256 -verify public.pem -signature signature.bin test_inputs/sample.txt
