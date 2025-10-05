import zipfile
from flu.extractor import extract_zip


def test_extract_zip(tmp_path):
    # Create dummy zip
    zip_path = tmp_path / "test.zip"
    with zipfile.ZipFile(zip_path, "w") as zipf:
        test_file = tmp_path / "hello.txt"
        test_file.write_text("Hello world")
        zipf.write(test_file, arcname="hello.txt")

    extract_dir = tmp_path / "output"
    extract_zip(str(zip_path), str(extract_dir))

    assert (extract_dir / "hello.txt").exists()
    assert (extract_dir / "hello.txt").read_text() == "Hello world"
