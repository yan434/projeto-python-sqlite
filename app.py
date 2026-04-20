import sqlite3

def executar_banco():
    try:
       
        with sqlite3.connect('empresa.db') as conexao:
            cursor = conexao.cursor()
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS produtos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    quantidade INTEGER,
                    preco REAL
                )
            ''')
            
            cursor.execute("INSERT INTO produtos (nome, quantidade, preco) VALUES (?, ?, ?)",
                           ('Teclado Mecânico', 15, 250.00))
            
            conexao.commit()
            print("Sucesso!")

            cursor.execute("SELECT * FROM produtos")
            for linha in cursor.fetchall():
                print(f" Produto: {linha}")

    except sqlite3.Error as e:
      
        print(f" Erro: {e}")


if __name__ == "__main__":
    executar_banco()


   