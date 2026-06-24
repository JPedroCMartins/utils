import os

class MenuASCII:
    """Classe responsável por desenhar e gerenciar menus no terminal."""
    
    def __init__(self, titulo, largura=40):
        self.titulo = titulo
        self.largura = largura
        self.opcoes = {}  # Armazena as teclas e suas respectivas ações
    
    def adicionar_opcao(self, tecla, descricao, acao=None):
        """Adiciona uma nova opção ao menu."""
        self.opcoes[str(tecla).lower()] = {'descricao': descricao, 'acao': acao}
        
    def _limpar_tela(self):
        """Limpa a tela do terminal."""
        os.system('cls' if os.name == 'nt' else 'clear')

    def _imprimir_linha_vazia(self):
        print("||" + " " * (self.largura - 4) + "||")

    def _imprimir_separador(self):
        print("=" * self.largura)

    def exibir(self):
        """Monta e imprime o design do menu dinamicamente."""
        self._limpar_tela()
        self._imprimir_separador()
        self._imprimir_linha_vazia()
        
        # Centraliza o título
        titulo_formatado = self.titulo.center(self.largura - 4)
        print(f"||{titulo_formatado}||")
        
        self._imprimir_linha_vazia()
        self._imprimir_separador()
        self._imprimir_linha_vazia()
        
        # Imprime as opções dinamicamente
        for tecla, dados in self.opcoes.items():
            texto_opcao = f"  [{tecla}] {dados['descricao']}"
            espacos = " " * (self.largura - 4 - len(texto_opcao))
            print(f"||{texto_opcao}{espacos}||")
            
        self._imprimir_linha_vazia()
        self._imprimir_separador()

    def executar(self):
        """Inicia o loop de interação do menu."""
        while True:
            self.exibir()
            escolha = input("\nEscolha uma opção: ").strip().lower()
            
            if escolha in self.opcoes:
                acao = self.opcoes[escolha]['acao']
                
                # Executa a função vinculada, se existir
                if acao:
                    acao()
                
                # Se a escolha for 'q', interrompe o loop
                if escolha == 'q':
                    break
            else:
                print("\n❌ Opção inválida!")
                input("Pressione Enter para tentar novamente...")


class App:
    """Classe principal da aplicação."""
    
    def __init__(self):
        # Instancia e configura o menu principal
        self.menu = MenuASCII("🚀 Scripts Uteis v1.0")
        
        # Registra as opções e passa os métodos (callbacks) que elas devem executar
        self.menu.adicionar_opcao('1', 'PDF Scripts', self.modulo_pdf)
        self.menu.adicionar_opcao('2', 'Planilhas Excel', self.modulo_excel)
        self.menu.adicionar_opcao('q', 'Sair', self.sair)

    def iniciar(self):
        # Inicia a aplicação
        self.menu.executar()

    # --- Módulos / Ações ---
    
    def modulo_pdf(self):
        print("\n📄 Abrindo módulo de PDF Scripts...")
        # Lógica do script PDF entraria aqui
        input("Pressione Enter para voltar ao menu...")
        
        
    def sair(self):
        print("\n👋 Encerrando o programa. Até logo!")


if __name__ == "__main__":
    app = App()
    app.iniciar()