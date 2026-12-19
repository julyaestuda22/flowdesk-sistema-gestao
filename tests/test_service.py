import tempfile
import unittest
from pathlib import Path

from src.service import (
    build_report, create_request, list_requests, search_requests, update_status
)


class FlowDeskTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "test.db"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_create_and_list_request(self):
        request_id = create_request(
            "Acesso ao sistema", "Usuário precisa de acesso", "Ana", "Alta",
            self.db_path
        )
        items = list_requests(self.db_path)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["id"], request_id)
        self.assertEqual(items[0]["status"], "Aberta")

    def test_search_request(self):
        create_request("Erro no relatório", "Relatório não carrega", "Bruno",
                       db_path=self.db_path)
        self.assertEqual(len(search_requests("relatório", self.db_path)), 1)

    def test_update_status(self):
        request_id = create_request("Configuração", "Ajustar perfil", "Carla",
                                    db_path=self.db_path)
        self.assertTrue(update_status(request_id, "Concluída", self.db_path))
        self.assertEqual(list_requests(self.db_path)[0]["status"], "Concluída")

    def test_reject_empty_required_fields(self):
        with self.assertRaises(ValueError):
            create_request("", "Descrição", "Davi", db_path=self.db_path)

    def test_report(self):
        create_request("Solicitação 1", "Descrição 1", "Eva", "Alta", self.db_path)
        create_request("Solicitação 2", "Descrição 2", "Fábio", "Baixa", self.db_path)
        report = build_report(self.db_path)
        self.assertEqual(report["total"], 2)
        self.assertEqual(report["by_priority"]["Alta"], 1)


if __name__ == "__main__":
    unittest.main()
