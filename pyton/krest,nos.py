import random
import os

def create_stats_folder():
    if not os.path.exists("game_stats"):
        os.makedirs("game_stats")

def save_result(result, field_size, game_mode):
    game_number = len(os.listdir("game_stats")) + 1
    filename = f"game_stats/game_{game_number}.txt"
    
    with open(filename, "w", encoding="utf-8") as file:
        file.write(f"Размер поля: {field_size}x{field_size}\n")
        file.write(f"Режим игры: {game_mode}\n")
        file.write(f"Результат: {result}\n")
    
    return filename

def create_board(size):
    board = []
    for i in range(size):
        row = [' ' for _ in range(size)]
        board.append(row)
    return board

def show_board(board):
    size = len(board)
    print()
    
    print("   " + "   ".join(str(i+1) for i in range(size)))
    
    for i in range(size):
        print(f"{i+1}  " + " | ".join(board[i]))
        
        if i < size - 1:
            separator = "---" * size + "-" * (size - 1)
            print("   " + separator)
    print()

def check_win(board):
    size = len(board)
    
    for row in board:
        if row[0] != ' ' and all_same(row):
            return row[0]
    
    for column in range(size):
        col = []
        for row in range(size):
            col.append(board[row][column])
        
        if col[0] != ' ' and all_same(col):
            return col[0]
    
    diag1 = []
    diag2 = []
    for i in range(size):
        diag1.append(board[i][i])
        diag2.append(board[i][size-1-i])
    
    if diag1[0] != ' ' and all_same(diag1):
        return diag1[0]
    if diag2[0] != ' ' and all_same(diag2):
        return diag2[0]
    
    return None

def all_same(lst):
    first = lst[0]
    for element in lst:
        if element != first:
            return False
    return True

def board_full(board):
    for row in board:
        for cell in row:
            if cell == ' ':
                return False
    return True

def get_player_move(board, player):
    size = len(board)
    
    while True:
        try:
            move = input(f"Игрок {player}, введите строку и столбец (пример: 1 2): ")
            numbers = move.split()
            
            if len(numbers) != 2:
                print("Нужно ввести два числа!")
                continue
            
            row = int(numbers[0])
            col = int(numbers[1])
            
            if row < 1 or row > size or col < 1 or col > size:
                print(f"Числа должны быть от 1 до {size}!")
                continue
            
            if board[row-1][col-1] != ' ':
                print("Эта клетка уже занята!")
                continue
            
            board[row-1][col-1] = player
            break
            
        except ValueError:
            print("Пожалуйста, вводите только числа!")

def computer_move(board):
    size = len(board)
    free_cells = []
    
    for i in range(size):
        for j in range(size):
            if board[i][j] == ' ':
                free_cells.append((i, j))
    
    if free_cells:
        row, col = random.choice(free_cells)
        board[row][col] = 'O'

def choose_game_mode():
    while True:
        print("\nВыберите режим игры:")
        print("1 - Два игрока")
        print("2 - Игрок против компьютера")
        
        try:
            choice = int(input("Ваш выбор (1 или 2): "))
            if choice == 1 or choice == 2:
                return choice
            else:
                print("Пожалуйста, введите 1 или 2")
        except ValueError:
            print("Пожалуйста, введите число!")

def get_board_size():
    while True:
        try:
            size = int(input("Введите размер игрового поля (минимум 3): "))
            if size >= 3:
                return size
            else:
                print("Размер поля должен быть не меньше 3!")
        except ValueError:
            print("Пожалуйста, введите число!")

def ask_play_again():
    while True:
        answer = input("\nХотите сыграть еще раз? (да/нет): ").lower()
        if answer in ['да', 'д']:
            return True
        elif answer in ['нет', 'н']:
            return False
        else:
            print("Пожалуйста, ответьте 'да' или 'нет'")

def main():
    create_stats_folder()
    
    print("ИГРА В КРЕСТИКИ-НОЛИКИ")
    
    while True:
        mode = choose_game_mode()
        mode_text = "Два игрока" if mode == 1 else "Игрок против компьютера"
        
        board_size = get_board_size()
        current_player = random.choice(['X', 'O'])
        print(f"\nПервым ходит игрок: {current_player}")
        
        board = create_board(board_size)
        game_over = False
        
        show_board(board)
        
        while not game_over:
            
            if mode == 2 and current_player == 'O':
                print("Компьютер делает ход")
                computer_move(board)
                show_board(board)
            else:
                get_player_move(board, current_player)
                show_board(board)
            
            winner = check_win(board)
            if winner:
                result = f"Победил игрок {winner}!"
                print(f"\n{result}")
                save_result(result, board_size, mode_text)
                game_over = True
                continue
            
            if board_full(board):
                result = "Ничья!"
                print(f"\n{result}")
                save_result(result, board_size, mode_text)
                game_over = True
                continue
            
            current_player = 'O' if current_player == 'X' else 'X'
        
        if not ask_play_again():
            print("\nСпасибо за игру! До свидания!")
            break
        
        print("\n" + "="*50)

if __name__ == "__main__":
    main()