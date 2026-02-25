import unittest
import sys
from unittest.mock import patch, Mock, MagicMock
import pokemon_service


class TestPokemonService(unittest.TestCase):
    @patch("pokemon_service.requests.get")
    def test_get_pokemon_info(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"pokemon_name": "pikachu"}
        mock_get.return_value = mock_response
        result = pokemon_service.PokemonService().get_pokemon_info("pikachu")
        self.assertEqual(result, {"pokemon_name": "pikachu"})
        mock_get.assert_called_once_with("https://pokeapi.co/api/v2/pokemon/pikachu")

mock_google = MagicMock()
mock_translate = mock_google.cloud.translate
mock_client_instance = MagicMock()
mock_translate.TranslationServiceClient.return_value = mock_client_instance
mock_client_instance.location_path.return_value = "projects/mock/global"
mock_translation = MagicMock()
mock_translation.translated_text = "Pikachu"
mock_response = MagicMock()
mock_response.translations = [mock_translation]
mock_client_instance.translate_text.return_value = mock_response

sys.modules["google"] = mock_google
sys.modules["google.cloud"] = mock_google.cloud
sys.modules["google.cloud.translate"] = mock_translate
from pokemon_name_translator import PokemonNameTranslator

class TestPokemonTranslator(unittest.TestCase):

    def test_translate(self):
        translator = PokemonNameTranslator()
        result = translator.translate("pikachu")
        self.assertEqual(result, "Pikachu")
        mock_client_instance.translate_text.assert_called_once()


mock_os = MagicMock()
mock_os_path = mock_os.path
mock_pdfkit = MagicMock()
mock_config = mock_pdfkit.configuration(wkhtmltopdf=mock_os_path.abspath(mock_os_path.join("wkhtmltox", "bin","wkhtmltopdf.exe")))
sys.modules["pdfkit"] = mock_pdfkit
sys.modules["os"] = mock_os
import pokemon_report

class TestPokemonReport(unittest.TestCase):
    def test_generate_report(self):
        report = pokemon_report.PokemonReport()
        pokemon_info = {"height": 0.4, "weight": 6, "abilities": [{"ability": {"name": "Lightning Rod"}}, {"ability": {"name": "Static"}}]}
        translated_name = "Pikachu"
        output_pdf = "output.pdf"
        report.generate_report(pokemon_info, translated_name, output_pdf)
        mock_pdfkit.from_file.assert_called_once()



if __name__ == "__main__":
    unittest.main()