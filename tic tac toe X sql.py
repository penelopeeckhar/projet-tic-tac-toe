import sqlite3
import tkinter as tk
from tkinter import messagebox, simpledialog
import random

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.geometry("800x800")
        self.root.configure(bg="#333")

        # Connexion à la base de données
        self.conn = sqlite3.connect("tictactoe.db")
        self.cursor = self.conn.cursor()
        self.create_table()

        self.board = [""] * 9
        self.current_player = "X"
        self.playing_with_computer = False
        self.difficulty = "Facile"
        self.scores = {"X": 0, "O": 0}

        self.player_names = {"X": None, "O": None}  # Stocker les noms des joueurs
        self.create_widgets()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS players (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            difficulty TEXT NOT NULL,
            score INTEGER DEFAULT 0
        )
        """)
        self.conn.commit()

    def create_widgets(self):
        # Title Label
        self.title_label = tk.Label(
            self.root, text="Tic Tac Toe", font=("Arial", 24, "bold"), bg="#333", fg="#fff"
        )
        self.title_label.pack(pady=10)

        # Scoreboard
        self.score_label = tk.Label(
            self.root, text=f"Player X: {self.scores['X']}  |  Player O: {self.scores['O']}",
            font=("Arial", 16), bg="#333", fg="#fff"
        )
        self.score_label.pack(pady=5)

        # Mode Selection
        self.mode_label = tk.Label(
            self.root, text="Choisir le Mode:", font=("Arial", 14), bg="#333", fg="#fff"
        )
        self.mode_label.pack(pady=5)

        self.player_vs_player_button = tk.Button(
            self.root, text="Player vs Player", font=("Arial", 12), bg="#555", fg="#fff",
            command=self.start_pvp
        )
        self.player_vs_player_button.pack(pady=5)

        self.player_vs_computer_button = tk.Button(
            self.root, text="Player vs Computer", font=("Arial", 12), bg="#555", fg="#fff",
            command=self.start_pvc
        )
        self.player_vs_computer_button.pack(pady=5)

        # Difficulty Selection for Computer Mode
        self.difficulty_label = tk.Label(
            self.root, text="Difficulté:", font=("Arial", 14), bg="#333", fg="#fff"
        )
        self.difficulty_label.pack(pady=5)

        self.easy_button = tk.Button(
            self.root, text="Facile", font=("Arial", 12), bg="#555", fg="#fff",
            command=lambda: self.set_difficulty("Facile")
        )
        self.easy_button.pack(padx=10 , pady=5)

        self.hard_button = tk.Button(
            self.root, text="Difficile", font=("Arial", 12), bg="#555", fg="#fff",
            command=lambda: self.set_difficulty("Difficile")
        )
        self.hard_button.pack(padx=10 , pady=5)

        # Show Players Button
        self.show_players_button = tk.Button(
            self.root, text="Afficher les Joueurs", font=("Arial", 12), bg="#555", fg="#fff",
            command=self.show_player_names
        )
        self.show_players_button.pack(side="right",pady=20,padx=20)

        # Delete History Button
        self.delete_history_button = tk.Button(
            self.root, text="Supprimer l'Historique", font=("Arial", 12), bg="#ff4d4d", fg="#fff",
            command=self.delete_player_history
        )
        self.delete_history_button.pack(side="left", pady=20, padx=20)

        # Game Board
        self.board_frame = tk.Frame(self.root, bg="#333")
        self.board_frame.pack(pady=20)

        self.buttons = []
        for i in range(9):
            button = tk.Button(
                self.board_frame, text="", font=("Arial", 24, "bold"), width=5, height=2,
                bg="#fff" if (i // 3 + i % 3) % 2 == 0 else "#000", fg="#000",
                command=lambda i=i: self.make_move(i)
            )
            button.grid(row=i // 3, column=i % 3, padx=5, pady=5)
            self.buttons.append(button)

        # Reset Button
        self.reset_button = tk.Button(
            self.root, text="Recommencer le jeu", font=("Arial", 12), bg="#555", fg="#fff",
            command=self.reset_game
        )
        self.reset_button.pack(pady=5)

    def start_pvp(self):
        self.playing_with_computer = False
        self.get_player_names()
        self.reset_game()
        messagebox.showinfo("Mode sélectionné", "Tu as choisi le mode Player vs Player.")

    def start_pvc(self):
        self.playing_with_computer = True
        self.get_player_names(single_player=True)
        self.reset_game()
        messagebox.showinfo("Mode sélectionné", "Tu as choisi le mode Player vs Computer.")

    def get_player_names(self, single_player=False):
        name_x = simpledialog.askstring("Le nom du Joueur X", "Entrer le nom du Joueur X:")
        self.player_names["X"] = name_x

        if not single_player:
            name_o = simpledialog.askstring("Le nom du Joueur O", "Entrer le nom du Joueur O:")
            self.player_names["O"] = name_o
        else:
            self.player_names["O"] = "Computer"

        # Enregistrer les joueurs dans la base de données
        for player, name in self.player_names.items():
            self.cursor.execute("INSERT INTO players (name, difficulty) VALUES (?, ?)", (name, self.difficulty))
        self.conn.commit()

    def set_difficulty(self, difficulty):
        self.difficulty = difficulty
        messagebox.showinfo("Difficulté Selectionné", f"Difficulté selectionné est : {difficulty}.")

    def make_move(self, index):
        if self.board[index] == "":
            self.board[index] = self.current_player
            self.buttons[index].config(text=self.current_player, fg="#FF0000" if self.current_player == "X" else "#0000FF")

            if self.check_winner(self.current_player):
                 messagebox.showinfo("Game Over", f"Joueur {self.current_player} a gagné!")
                 self.scores[self.current_player] += 1
                 self.update_database_score(self.current_player)  # Ajout de la mise à jour DB
                 self.update_scores()
                 self.reset_game()
                 return


            if "" not in self.board:
                messagebox.showinfo("Game Over", "C'est une égalité !")
                self.reset_game()
                return

            if self.playing_with_computer and self.current_player == "X":
                self.current_player = "O"
                self.computer_move()
            else:
                self.current_player = "O" if self.current_player == "X" else "X"

    def computer_move(self):
        if self.difficulty == "Facile":
            empty_indices = [i for i, value in enumerate(self.board) if value == ""]
            move = random.choice(empty_indices)
        else:  # Hard difficulty: a smarter move
            move = self.smart_move()
        self.make_move(move)

    def smart_move(self):
        # Check for a winning move
        for i in range(9):
            if self.board[i] == "":
                self.board[i] = self.current_player
                if self.check_winner(self.current_player):
                    self.board[i] = ""
                    return i
                self.board[i] = ""

        # Block opponent's winning move
        opponent = "X" if self.current_player == "O" else "O"
        for i in range(9):
            if self.board[i] == "":
                self.board[i] = opponent
                if self.check_winner(opponent):
                    self.board[i] = ""
                    return i
                self.board[i] = ""

        # Otherwise, choose a random move
        empty_indices = [i for i, value in enumerate(self.board) if value == ""]
        return random.choice(empty_indices)

    def check_winner(self, player):
        win_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
            [0, 4, 8], [2, 4, 6]             # Diagonals
        ]
        for combo in win_combinations:
            if all(self.board[i] == player for i in combo):
                return True
        return False

    def update_scores(self):
        self.score_label.config(
            text=f"Joueur X: {self.scores['X']}  |  Joueur O: {self.scores['O']}"
        )

    def reset_game(self):
        self.board = [""] * 9
        self.current_player = "X"
        for button in self.buttons:
            button.config(text="", bg="#fff" if (self.buttons.index(button) // 3 + self.buttons.index(button) % 3) % 2 == 0 else "#000")

    def show_player_names(self):
        try:
            self.cursor.execute("SELECT name, difficulty, score FROM players")
            players = self.cursor.fetchall()

            if players:
                player_list = ""
                for player in players:
                    player_list += f"Name: {player[0]}\nDifficulty: {player[1]}\nScore: {player[2]}\n\n"
                messagebox.showinfo("Liste des Joueurs", f"Joueurs Enregistrés :\n\n{player_list}")
            else:
                messagebox.showinfo("Liste des Joueurs", "Pas cdde Joueurs trouvé dans le database.")
        except sqlite3.Error as e:
            messagebox.showerror("erreur de Database", f"Erreur lors de la récupération des données du Joueur: {e}")

    def delete_player_history(self):
        confirm = messagebox.askyesno("Supprimer l'Historique", "Êtes-vous sûr de vouloir supprimer tout l’historique des Joueurs ?")
        if confirm:
            try:
                self.cursor.execute("DELETE FROM players")
                self.conn.commit()
                messagebox.showinfo("Historique supprimé", "Tout l'historique des joueurs a été supprimé.")
            except sqlite3.Error as e:
                messagebox.showerror("Erreur de Database", f"Erreur lors de la suppression de l'historique du joueur: {e}")
    
    def update_database_score(self, player):
            try:
              self.cursor.execute("UPDATE players SET score = score + 1 WHERE name = ?", (self.player_names[player],))
              self.conn.commit()
            except sqlite3.Error as e:
              messagebox.showerror("Erreur de Database", f"Erreur lors de la mise à jour du score : {e}")


# Main Program
if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()
