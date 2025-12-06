with open('chall.png', 'rb') as f:
    chall_data = f.read()

start_pos = chall_data.find(b'DNEI')
if start_pos == -1:
    print("Error: Could not find reversed IEND marker!")
    exit(1)
end_pos = chall_data.find(b'GNP', start_pos)
if end_pos == -1:
    print("Error: Could not find reversed PNG header!")
    exit(1)

print(f"Found reversed IEND (start) at position: {start_pos}")
print(f"Found reversed PNG header (end) at position: {end_pos}")

rev_sign_end = end_pos + len(b'GNP') + 5
null_start = start_pos
while null_start > 0 and chall_data[null_start - 1] == 0:
    null_start -= 1
null_end = rev_sign_end
while null_end < len(chall_data) and chall_data[null_end] == 0:
    null_end += 1

extracted_with_nulls = chall_data[null_start:null_end]
trimmed_start = 0
while trimmed_start < len(extracted_with_nulls) and extracted_with_nulls[trimmed_start] == 0:
    trimmed_start += 1
trimmed_end = len(extracted_with_nulls)
while trimmed_end > 0 and extracted_with_nulls[trimmed_end - 1] == 0:
    trimmed_end -= 1

rev_png = extracted_with_nulls[trimmed_start:trimmed_end]
original_png = rev_png[::-1]
with open('extracted_final.png', 'wb') as f:
    f.write(original_png)

print(f"Output file: extracted_final.png")

#if original_png[:8] == b'\x89\x50\x4e\x47\x0d\x0a\x1a\x0a':
#    print("Valid PNG signature confirmed")
#else:
#    print("PNG signature not valid")
#    print(f"First 16 bytes: {original_png[:16].hex()}")
