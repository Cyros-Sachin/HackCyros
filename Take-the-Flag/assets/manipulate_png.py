with open('fake.png', 'rb') as f:
    png1_data = f.read()
with open('flag.png', 'rb') as f:
    png2_data = f.read()

rev_png2 = png2_data[::-1]
null_bytes_count = 50
modified_png2 = b'\x00' * null_bytes_count + rev_png2 + b'\x00' * null_bytes_count

middle_pos = len(png1_data) // 2
result = png1_data[:middle_pos] + modified_png2 + png1_data[middle_pos:]
with open('chall.png', 'wb') as f:
    f.write(result)

print("Created: chall.png")
