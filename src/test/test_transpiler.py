import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from mexpy.CLI import main


class TranspilerTests(unittest.TestCase):
    def test_cli_transpiles_and_executes_file_contents(self):
        with tempfile.TemporaryDirectory() as directory:
            source_path = Path(directory) / "programa.mexpy"
            source_path.write_text("decir('hola')\n", encoding="utf-8")
            output = io.StringIO()

            with redirect_stdout(output):
                result = main(["--archivo", str(source_path)])

        self.assertEqual(result, 0)
        self.assertEqual(output.getvalue(), "hola\n")


if __name__ == "__main__":
    unittest.main()
