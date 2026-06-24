from app.menu_ascii import MenuASCII


class App:
    """Classe principal da aplicação."""
    
    def __init__(self):
        # Instancia e configura o menu principal
        self.menu = MenuASCII("🚀 Scripts Uteis v1.0")
        
        # Registra as opções e passa os métodos (callbacks) que elas devem executar
        self.menu.adicionar_opcao('1', 'PDF Scripts', self.modulo_pdf)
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