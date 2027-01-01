"""Regressão da peça de conversão (AC-VENDA-INTEGRATION-001).

Testes locais, só biblioteca padrão, sem rede, sem dado de cliente e sem
fixture persistente. Verificam o que as skills e docs dizem e o exemplo
sintético que elas entregam; não executam o Space nem publicam nada.
Rodar: python3 -I -m unittest discover -s tests/skills -v
"""
import hashlib
import importlib.util
import re
import unicodedata
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTEUDO = ROOT / ".agents/skills/conteudo-social/SKILL.md"
STUDIO = ROOT / ".agents/skills/agent-content-carousel-studio/SKILL.md"
BENCH = ROOT / ".agents/skills/agent-content-carousel-studio/references/benchmark.md"
CARROSSEL = ROOT / "skills/carrossel-com-imagens/SKILL.md"
QUALIF = ROOT / ".agents/skills/qualificacao-diagnostico/SKILL.md"
REVOPS = ROOT / ".agents/skills/metricas-revops/SKILL.md"
ERR = ROOT / "skills/engenharia-reversa-resultados/SKILL.md"
PRECED = ROOT / ".agents/skills/PRECEDENCIA-CADENCIA.md"
INDICE = ROOT / ".agents/skills/README.md"
ANALISADOR = ROOT / "analisador.md"
PROPOSTA = ROOT / "docs/operacao/PROPOSTA-AC-VENDA-INTEGRATION-001.md"
TOCADOS = [CONTEUDO, STUDIO, BENCH, CARROSSEL, QUALIF, REVOPS, ERR, INDICE,
           PROPOSTA, ROOT / "CHANGELOG.md", Path(__file__).resolve()]

# Impressões digitais (sha256 truncado) das linhas do material externo
# privado. Só o hash fica no repo: serve para provar que a copy não entrou.
FONTE_PRIVADA = frozenset([
    "0503c65cd7d5e66d", "06ad34ae52235a54", "07f8978a0468d47d", "0862891a0b7c5c0e",
    "0a65498382c4cc0a", "0b11f997cf012996", "1301cbfd38bebcd0", "13c9a3cce42b6b3b",
    "14450386a5404a98", "15c63730d07dd957", "1d558ac636a9f0fb", "1fb220f2d6cdc64d",
    "20492d192619c634", "2093414706fc8c97", "2ab9a4bdc1034623", "3395de59f49ce209",
    "36bfc44b45d5b42c", "37f626847d9ee93a", "38ba42b92deaaa85", "3feb7ca8d9f681ed",
    "439766d260035775", "445ca09183a7aff3", "45f77381a15321db", "4628704ad8c0e4de",
    "4ae5faa514c2e681", "4e6483020a22230e", "4ec498a657eacbe3", "4fb8898fa0409cc0",
    "50845a6bbbabc62d", "53866a1369f59faa", "542b689379a7ddcd", "58d3b4c817243d31",
    "5ab5698c99aa3657", "6052bd7ac2929a68", "62c917b5e6027deb", "62d8ee16b7255feb",
    "643d38bd899d1e6c", "677ae46afa6d7ad7", "683eddf032100f16", "6bb87ba91dc5bb34",
    "7169512cdafe6e51", "737e85ef82afdceb", "73cf256dcd1a56ab", "76204da5a2f0bc0e",
    "77386b3e607c5b56", "78ae26744451014e", "7dc4111a7beeaf3e", "7dd05929bf711ab1",
    "8153ab7587e2a398", "82dee6c0f52a1531", "8307fc843dd2ae69", "897e23b56f82f9d0",
    "8c79d5bd95b0bfba", "8e77b0fab0cc26ae", "915452ea0c2a953a", "915f21b082582a3f",
    "92a760f63ee043e1", "9387348a081af6bc", "939e4a31753cfba5", "94324887779fcf74",
    "9a57638f410293fe", "a12ec32a73f11269", "a310f371607588b3", "a51615dfe762f490",
    "a6cf7b5cc5366f7d", "aac5b293bbacda65", "acf901a5a7d4cf4d", "afb1d24e987ee412",
    "b354fa4a6119e8fc", "b55b9531201679a7", "b6441306859dcbcc", "b8ead615ce01d9c5",
    "bcbac2b55612d01f", "bdb641d3fc0c6333", "be50d516aa80cb4e", "c2cfd595bb4e5f41",
    "c83375a239eeedb2", "ccdf4c40c7bd9d28", "cce86127bf7070b0", "cdbbd22e95b42461",
    "cde1ad6dd577ae7c", "d2f9edf5b36bbfca", "d5d507a85574e2b8", "dc37e90ccc15dfcd",
    "dc3d260a5ad6bc79", "dc6462f7efed4a69", "e06c287fb6c1f20e", "e15cea4c546c71af",
    "eaf55fbfaa0dbd98", "eb0e148c1bf351ba", "ec3be0419bfd29d6", "ed49d2a3bfbce529",
    "f6c2c9cd0b9052d9", "f6e25bf48bdd3cfe", "fc54b5ce449a545d", "fed5ee63e521d60a",
    "ffebaf233da1814d",])

# Pedido comercial = verbo de ação dirigido ao leitor. Navegação ("desliza",
# "continua") não conta, mas também não pode virar segundo pedido.
PEDIDO = re.compile(r"\b(comenta|comente|salva|salve|compartilha|compartilhe|"
                    r"manda|mande|marca|marque|clica|clique|chama no)\b", re.I)


def ler(p):
    return p.read_text(encoding="utf-8")


def secao(texto, titulo):
    ini = texto.index(titulo)
    resto = texto[ini + len(titulo):]
    m = re.search(r"^#{2,3} ", resto, re.M)
    return resto[: m.start()] if m else resto


def exemplo_sintetico():
    return secao(ler(CONTEUDO), "### Exemplo sintético")


def pedidos_comerciais(texto):
    return [m.group(1).lower() for m in PEDIDO.finditer(texto)]


def normalizar(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def quality_gate():
    spec = importlib.util.spec_from_file_location("qg", ROOT / "scripts/quality_gate.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class T01CtaUnico(unittest.TestCase):
    def test_regra_escrita(self):
        self.assertIn("comentar **e** salvar", ler(CONTEUDO))

    def test_exemplo_tem_um_pedido(self):
        fio = secao(exemplo_sintetico(), "Versão Threads (fio):")
        self.assertEqual(pedidos_comerciais(fio), ["comenta"])

    def test_controle_dois_pedidos_reprova(self):
        sintetico = "Comenta ABC que eu te chamo. Salva esse carrossel."
        self.assertEqual(len(pedidos_comerciais(sintetico)), 2)

    def test_controle_navegacao_nao_conta(self):
        sintetico = "Desliza para ver. Continua no próximo. Comenta ABC."
        self.assertEqual(pedidos_comerciais(sintetico), ["comenta"])


class T02MaterialPrometido(unittest.TestCase):
    def test_exemplo_nao_promete_material(self):
        self.assertNotRegex(exemplo_sintetico().lower(), r"te mando|te envio")

    def test_aponta_para_o_avaliador(self):
        sec = secao(ler(CONTEUDO), "### CTA único")
        self.assertIn("§3.3", sec)
        self.assertIn("não vira Pronto", sec)
        self.assertIn("prometer material sem existir oferta definida", ler(ANALISADOR))


class T03SemDuplicarCta(unittest.TestCase):
    def test_regra(self):
        self.assertIn("não é duplicado em prévia, cópia ou montagem", ler(CONTEUDO))


class T04DadoAusente(unittest.TestCase):
    def test_na_e_sem_ranking_inventado(self):
        sec = secao(ler(CONTEUDO), "### Dados antes do texto (quando existirem)")
        self.assertIn("`NA`", sec)
        self.assertIn("nunca ranking inventado", sec)
        self.assertIn("mesma janela de idade", sec)


class T05SinalNaoEhLead(unittest.TestCase):
    def test_triagem(self):
        q = ler(QUALIF)
        self.assertIn("Comentar a palavra-chave não é intenção de compra", q)
        self.assertIn("não movem ninguém no funil", q)
        self.assertIn("Sinal de conteúdo (salvamento, compartilhamento, comentário) não é estágio", ler(REVOPS))


class T06SemSequenciaNova(unittest.TestCase):
    def test_pediu_material_e_sumiu(self):
        q = ler(QUALIF)
        self.assertIn("não ganha sequência nova", q)
        self.assertIn("`.agents/skills/PRECEDENCIA-CADENCIA.md`", q)
        self.assertIn("Resposta humana, sem sequência automática", ler(PRECED))


class T07OptOutEConversaAtiva(unittest.TestCase):
    def test_opt_out_e_estagio(self):
        q = secao(ler(QUALIF), "## Comentário e DM inbound")
        self.assertRegex(q, r"\| opt-out \|.*Nenhum contato")
        self.assertIn("Quem está em conversa não entra em sequência automática", q)
        self.assertIn("Estágio só avança com evidência", q)


class T08ExperienciaPendente(unittest.TestCase):
    def test_exemplo_sem_lacuna(self):
        self.assertNotRegex(exemplo_sintetico(), r"\[[^\]]+\]")

    def test_mao_preservada(self):
        c = ler(CONTEUDO)
        self.assertIn("✋ preservado quando", c)
        self.assertIn("sem confirmação dele,\n  não vira Pronto", c)
        self.assertIn("nunca limpam o ✋", ler(ANALISADOR))


class T09QuantidadeLivre(unittest.TestCase):
    def test_studio(self):
        s = ler(STUDIO)
        self.assertIn("4, 7 ou 10 são válidos", s)
        self.assertIn("não fixar dez", s)
        self.assertIn("AIDA é uma opção de roteiro", s)
        self.assertIn("nunca um número fixo", ler(CONTEUDO))


class T10ArteReprovada(unittest.TestCase):
    def test_bloqueadores_e_regressoes(self):
        s = ler(STUDIO)
        self.assertIn("glifo ausente", s)
        self.assertIn("texto de produção na arte", s)
        b = ler(BENCH)
        for caso in ("R13", "R14", "R15", "R16", "R17"):
            self.assertRegex(b, rf"\| {caso} ")


class T11ModoEProporcao(unittest.TestCase):
    def test_tabela_por_modo(self):
        c = ler(CARROSSEL)
        self.assertRegex(c, r"\| Foto real.*\| 4:5, 1080×1350")
        self.assertRegex(c, r"\| Personagem ilustrado.*proibido guia, contador")
        self.assertIn("só vale se o\nmanifesto da peça pedir", c)
        self.assertIn("Não incluir banner de rodapé, guia de slide, contador", ler(STUDIO))
        self.assertIn("@deniss.tech está estacionado", c)


class T12PausaEExperimentos(unittest.TestCase):
    def test_estado_preservado(self):
        c = ler(CONTEUDO)
        self.assertIn("**Postagem PAUSADA desde 2026-12-10**", c)
        self.assertIn("**Nada publica sem aprovação do Denis**", c)
        self.assertIn("vai para **Experimentos**", c)
        self.assertIn("Não vale para post espontâneo", " ".join(c.split()))


class T13Privacidade(unittest.TestCase):
    def test_padroes_do_quality_gate(self):
        qg = quality_gate()
        achados = []
        for p in TOCADOS:
            if p.name.startswith("test_"):
                continue
            for n, linha in enumerate(ler(p).splitlines(), 1):
                for rotulo, pat in qg.PRIVACY_PATTERNS.items():
                    if re.search(pat, linha) and not any(h in linha for h in qg.ALLOWED_EMAIL_HINTS):
                        achados.append(f"{p.name}:{n}: {rotulo}")
        self.assertEqual(achados, [])

    def test_copy_da_fonte_nao_entrou(self):
        achados = []
        for p in ROOT.rglob("*"):
            if ".git" in p.parts or not p.is_file() or p.suffix not in {".md", ".txt", ".py", ".html", ".yaml", ".json"}:
                continue
            for linha in p.read_text(encoding="utf-8", errors="ignore").splitlines():
                n = normalizar(linha)
                if len(n) >= 30 and hashlib.sha256(n.encode()).hexdigest()[:16] in FONTE_PRIVADA:
                    achados.append(str(p.relative_to(ROOT)))
        self.assertEqual(achados, [])

    def test_nome_do_metodo_externo_fora(self):
        for p in TOCADOS:
            self.assertNotIn(".".join("VENDA"), ler(p), p.name)


class T14AvaliadorIntacto(unittest.TestCase):
    def test_regua_vigente(self):
        a = ler(ANALISADOR)
        for trecho in ("Versão 1 — 08/12/2026", "qualquer eixo abaixo de 60",
                       "60 a 79 nos dois eixos", "80 ou mais nos dois eixos",
                       "**Máximo de 3 posts planejados por dia**"):
            self.assertIn(trecho, a)


class T15GrafoEReferencias(unittest.TestCase):
    def test_quality_gate_sem_achado_novo(self):
        qg = quality_gate()
        skills = dict(qg.skill_files(ROOT))
        for check in (qg.check_references, qg.check_privacy, qg.check_conflicts, qg.check_cycles):
            self.assertEqual(check(ROOT, skills), [], check.__name__)
        tocadas = {"conteudo-social", "agent-content-carousel-studio", "carrossel-com-imagens",
                   "qualificacao-diagnostico", "metricas-revops", "engenharia-reversa-resultados"}
        estrutura = [e for e in qg.check_structure(ROOT, skills) if e.split(":")[0] in tocadas]
        self.assertEqual(estrutura, [])

    def test_sem_skill_duplicada(self):
        qg = quality_gate()
        nomes = [n for n, _ in qg.skill_files(ROOT)]
        # domain-check já existe em .agents/skills e skills/ na main (achado
        # registrado na PR); o teste só barra duplicata nova.
        duplicadas = {n for n in nomes if nomes.count(n) > 1}
        self.assertLessEqual(duplicadas, {"domain-check"})
        self.assertFalse([n for n in nomes if re.search(r"^(venda|vende)|convers", n)])

    def test_indice_segue_precedencia(self):
        i = ler(INDICE)
        self.assertNotRegex(i, r"`cadencia-outbound`.*\| abordagem-whatsapp, metricas-revops \|")
        self.assertNotRegex(i, r"`metricas-revops`.*\| abordagem-whatsapp, cadencia-outbound \|")


class T16ExperimentoNaoVerificado(unittest.TestCase):
    def test_status(self):
        p = ler(PROPOSTA)
        self.assertIn("**Status:** NOT_VERIFIED", p)
        self.assertIn("Nada aqui está aprovado, publicado", p)
        self.assertIn("sem significância declarada", p)
        e = ler(ERR)
        self.assertIn("`docs/operacao/PROPOSTA-AC-VENDA-INTEGRATION-001.md`", e)
        self.assertIn("NÃO VERIFICADO", e)


if __name__ == "__main__":
    unittest.main()
