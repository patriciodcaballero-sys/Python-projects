import pygame, random, sys, time
#A00843576 Patricio David Caballero Contreras
#A01199576 Ian Eduardo García Chapa
   
#Start the game engine
pygame.init()


# Configuration of the screen
WIDTH, HEIGHT = 600, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))  # Tuple
pygame.display.set_caption("Numerical Dual N-Back")#The window title


# Fonts and Colors with RGB values
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (180, 180, 180)
BLUE = (70, 130, 180)
GREEN = (34, 177, 76)
RED = (200, 50, 50)


FONT = pygame.font.SysFont("arial", 32) #Font type and size
BIG_FONT = pygame.font.SysFont("arial", 40, bold=True) #Bigger font for titles and important text


# Grid parameters
GRID_SIZE = 3
CELL_SIZE = WIDTH // GRID_SIZE


# Auxiliary functions
def draw_text(text, font, color, x, y, center=True):
    #Show the text centered or at a specific position
    render = font.render(text, True, color)
    rect = render.get_rect(center=(x, y)) if center else render.get_rect(topleft=(x, y))
    SCREEN.blit(render, rect)


def draw_grid(highlight=None, number=None):
    #Start drawing the grid 3x3 and highlight a random cell
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            x, y = col * CELL_SIZE, row * CELL_SIZE
            rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(SCREEN, GRAY, rect, 2)
            if highlight == (row, col):
                pygame.draw.rect(SCREEN, BLUE, rect)
                if number:
                    draw_text(str(number), BIG_FONT, WHITE, x + CELL_SIZE//2, y + CELL_SIZE//2)


def get_random_position():
    #Get a random position in the grid
    return random.randint(0, GRID_SIZE - 1), random.randint(0, GRID_SIZE - 1)


def get_user_number(prompt_text, valid_range=None):
    #Here is where the user inputs a number with validation
    user_input = ""
    while True:
        SCREEN.fill(WHITE) #Fill the screen with white
        draw_text(prompt_text, FONT, BLACK, WIDTH//2, HEIGHT//2 - 50) #Prompt text
        draw_text(user_input or "_", BIG_FONT, BLUE, WIDTH//2, HEIGHT//2 + 20)
        pygame.display.flip()


        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and user_input.isdigit():
                    value = int(user_input)
                    if valid_range is None or value in valid_range:
                        return value
                    user_input = ""
                elif event.key == pygame.K_BACKSPACE:
                    user_input = user_input[:-1]
                elif event.unicode.isdigit():
                    user_input += event.unicode


# Logic of the game
def play_game():
    SCREEN.fill(WHITE)
    draw_text("Numerical Dual N-Back", BIG_FONT, BLACK, WIDTH//2, HEIGHT//2 - 100) #Game title
    draw_text("Press any key to start", FONT, BLACK, WIDTH//2, HEIGHT//2 + 50) #Prompt to start
    pygame.display.flip()
    #Wait for the user to press a key to start
    waiting = True #Wait for to press any key
    while waiting:
        for event in pygame.event.get(): #Event loop
            if event.type == pygame.QUIT: pygame.quit(); sys.exit() #Exit if the user closes the window
            if event.type == pygame.KEYDOWN: #If any key is pressed, exit the loop
                waiting = False #Exit the waiting loop
    SCREEN.fill(WHITE) #Clear the screen


    # Instructions
    draw_text("Game instructions:", BIG_FONT, BLACK, WIDTH//2, HEIGHT//2 - 250)


    # First step choose level
    draw_text(" First you choose the level you want to play (1-4):", FONT, BLACK, WIDTH//2, HEIGHT//2 )
    pygame.display.flip()
    time.sleep(4)
    SCREEN.fill(WHITE)
    # Second step explain levels 1 and 2
    draw_text("For levels 1 and 2:", FONT, BLACK, WIDTH//2, HEIGHT//2 - 120)
    draw_text("Remember the numbers that appear onscreen,", FONT, BLACK, WIDTH//2, HEIGHT//2 -30)
    draw_text("and multiply the last number by the current one.", FONT, BLACK, WIDTH//2, HEIGHT//2 )
    pygame.display.flip()
    time.sleep(4)
    SCREEN.fill(WHITE)
    # 3 step explain levels 3 and 4
    draw_text("For levels 3 and 4:", FONT, BLACK, WIDTH//2, HEIGHT//2 -120)
    draw_text("Multiply all the numbers that have appeared so far.", FONT, BLACK, WIDTH//2, HEIGHT//2 )
    pygame.display.flip()
    time.sleep(4)
    SCREEN.fill(WHITE)
    # 4 step explain rounds
    draw_text("Choose the amount of rounds you want to play.", FONT, BLACK, WIDTH//2, HEIGHT//2 -50)
    draw_text("(That number will be", FONT, BLACK, WIDTH//2, HEIGHT//2 )
    draw_text("the amount of multiplications you’ll do)", FONT, BLACK, WIDTH//2, HEIGHT//2 +30)
    pygame.display.flip()
    time.sleep(4)
    SCREEN.fill(WHITE)
    # 5 step explain how to end the game and how to continue playing
    draw_text("At the end:", FONT, BLACK, WIDTH//2, HEIGHT//2 -120)
    draw_text("If you want to continue playing type 'y'.", FONT, BLACK, WIDTH//2, HEIGHT//2 )
    draw_text("If you want to stop playing type 'n'.", FONT, BLACK, WIDTH//2, HEIGHT//2 +50)
    pygame.display.flip()
    time.sleep(4)


    #Executes the main game loop
    level = get_user_number("Choose level (1–4):", valid_range=range(1, 5))
    rounds = get_user_number("How many rounds do you want to play?")


    sequence, score = [], 0 #List to store the numbers and score counter
    time_limit = 4 if level in [2, 4] else 10 # Even levels have less time


    for r in range(rounds):
        # Show the number in a random position
        pos = get_random_position() #Call the function to get a random position
        num = random.randint(1, 9) # Random number between 1 and 9
        sequence.append(num)
        SCREEN.fill(WHITE)
        draw_grid(pos, num)    #Draw the grid with the highlighted cell and number
        draw_text(f"Round {r+1}/{rounds}", FONT, BLACK, WIDTH//2, 40) #Show the round number
        pygame.display.flip()
        time.sleep(1)


        # Clears the window
        SCREEN.fill(WHITE)
        draw_grid()
        pygame.display.flip()


        # Skip first round for comparison
        if r == 0:
            time.sleep(0.5)
            continue


        # Calculate expected answer based on level
        if level in [1, 2]:
            expected = sequence[-1] * sequence[-2]
        else:
            expected = 1
            for n in sequence:
                expected *= n


        # Entry of the player
        start_time = time.time()
        user_answer, answered = "", False #User answer and flag to check if answered
        while not answered: #While the user hasn't answered
            elapsed = time.time() - start_time #Calculate elapsed time
            remaining = time_limit - elapsed #Calculate remaining time
            SCREEN.fill(WHITE)
            draw_grid()
            draw_text(f"Round {r+1}/{rounds}", FONT, BLACK, WIDTH//2, 40)
            draw_text(f"Enter product ({remaining:.1f}s):", FONT, BLACK, WIDTH//2, 450)
            draw_text(user_answer or "_", BIG_FONT, BLUE, WIDTH//2, 520)
            pygame.display.flip()


            # Time out
            if remaining <= 0:
                feedback, color = f"⏱ Time up! Correct: {expected}", RED
                break


            for event in pygame.event.get(): #Event loop
                if event.type == pygame.QUIT: pygame.quit(); sys.exit() #Exit if the user closes the window
                if event.type == pygame.KEYDOWN: #If a key is pressed
                    if event.key == pygame.K_RETURN: #If Enter is pressed
                        if user_answer: #If the user has entered something
                            if int(user_answer) == expected: #Check if the answer is correct
                                score += 1
                                feedback, color = "✅ Correct!", GREEN
                            else:
                                feedback, color = f"❌ Incorrect! Right: {expected}", RED
                        else:
                            feedback, color = f"No answer! Correct: {expected}", RED
                        answered = True
                        break
                    elif event.key == pygame.K_BACKSPACE: #If Backspace is pressed
                        user_answer = user_answer[:-1] #Remove last character
                    elif event.unicode.isdigit(): #If a digit is pressed
                        user_answer += event.unicode


        # Shows feedback
        SCREEN.fill(WHITE)
        draw_text(feedback, BIG_FONT, color, WIDTH//2, HEIGHT//2)
        pygame.display.flip()
        time.sleep(1.5)


    # Final results
    accuracy = (score / (rounds - 1)) * 100 if rounds > 1 else 0 #Calculate accuracy
    SCREEN.fill(WHITE)
    draw_text("Goodjob!, you can do it", BIG_FONT, BLACK, WIDTH//2, HEIGHT//2)
    pygame.display.flip()
    time.sleep(2)
    SCREEN.fill(WHITE)
    draw_text("Game Over!", BIG_FONT, BLACK, WIDTH//2, 120)
    draw_text(f"Score: {score}/{rounds - 1}", FONT, BLUE, WIDTH//2, 220)
    draw_text(f"Accuracy: {accuracy:.1f}%", FONT, BLUE, WIDTH//2, 280)
    draw_text(f"Level completed: {level}", FONT, BLUE, WIDTH//2, 340)
    draw_text("Play again? (Y/N)", FONT, BLACK, WIDTH//2, 460)
    pygame.display.flip()


    # Ask to play again
    while True: #Event loop
        for event in pygame.event.get(): #Event loop
            if event.type == pygame.QUIT: pygame.quit(); sys.exit() #Exit if the user closes the window
            if event.type == pygame.KEYDOWN: #If a key is pressed
                if event.key == pygame.K_y: return True #Play again
            if event.key == pygame.K_n: return False #Exit the game


# Main loop
def main():
    #PERMIT PLAY AGAIN
    while True: #Main loop to allow replaying
        if not play_game(): #If the player doesn't want to play again
            break
    SCREEN.fill(WHITE)
    draw_text("Thanks for playing!", BIG_FONT, BLACK, WIDTH//2, HEIGHT//2)
    pygame.display.flip()
    time.sleep(2)
    SCREEN.fill(WHITE)
    draw_text("Made by Ian and Patricio", BIG_FONT, BLACK, WIDTH//2, HEIGHT//2)
    pygame.display.flip()
    time.sleep(2)
    pygame.quit()
    sys.exit()




if __name__ == "__main__":
    main() #Start the main function