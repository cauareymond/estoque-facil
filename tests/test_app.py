import unittest,tempfile
from pathlib import Path
from app import create_app
class TestEstoque(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.app=create_app({'TESTING':True,'DATABASE':str(Path(self.tmp.name)/'test.db')}); self.c=self.app.test_client()
        self.data=dict(nome='Arroz',categoria='Grãos',quantidade='2',unidade='kg',estoque_minimo='3')
    def tearDown(self): self.tmp.cleanup()
    def test_crud(self):
        self.assertEqual(self.c.post('/novo',data=self.data).status_code,302)
        self.assertIn(b'Arroz',self.c.get('/').data); self.assertIn(b'Baixo',self.c.get('/').data)
        self.data['quantidade']='10'; self.assertEqual(self.c.post('/editar/1',data=self.data).status_code,302)
        self.assertIn(b'Normal',self.c.get('/').data); self.assertNotIn(b'Arroz',self.c.get('/?q=oleo').data)
        self.assertEqual(self.c.post('/excluir/1').status_code,302); self.assertNotIn(b'Arroz',self.c.get('/').data)
    def test_invalid(self):
        for v in ['-1','nan','inf','']:
            self.data['quantidade']=v; self.assertEqual(self.c.post('/novo',data=self.data).status_code,400)
    def test_missing(self): self.assertEqual(self.c.get('/editar/99').status_code,404)
if __name__=='__main__': unittest.main()
