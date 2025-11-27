class Usuario:
    def __init__(self,id_usuario:str, nome_completo:str, email:str, senha:str, idade:int):
        self.__id_usuario = id_usuario
        self.__nome_completo = nome_completo
        self.__email = email
        self.__senha = senha
        self.__idade = idade
               
    def get_id_usuario(self):
        return self.__id_usuario
    
    def get_nome(self):
        return self.__nome_completo
    
    def get_email(self):
        return self.__email
        
    def get_senha(self):
        return self.__senha
    
    def get_idade(self):
        return self.__idade
    
    
    def set_email (self, novo_email:str):
        
        if '@' in novo_email and novo_email != None:
            self.__email = novo_email
        else:
            print('Email inválido!\n')
            
    
    def set_senha(self, nova_senha:str):
        if len(nova_senha) >= 8:
            self.__senha = nova_senha
        else:
            print('Senha inválida!\n')
            
    def set_idade(self, nova_idade:int):
        if nova_idade >= 13:
            self.__idade = nova_idade
        else:
            print('Sua idadde não é válida para fazer o cadastro\n')
        
                
def mostrar_dados():  
    print(f'ID: {perfil_teste1.get_id_usuario()}')
    print(f'Nome: {perfil_teste1.get_nome()}')
    print(f'Email: {perfil_teste1.get_email()}')
    print(f'Idade: {perfil_teste1.get_idade()}')
    

perfil_teste1 = Usuario('MariaMariazinha','Maria da Silva','maria@gmail.com', 'minhasenha123',20)

perfil_teste1.set_email(input('Digite o novo email: '))
perfil_teste1.set_senha(input('Digite a nova senha: '))
perfil_teste1.set_idade(int(input('Digite sua idade: ')))

mostrar_dados()


    