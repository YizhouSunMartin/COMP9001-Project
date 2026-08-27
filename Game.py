from BlackJack import Deck, calculate_score, is_bust, five_card_charlie, can_split
from Revolver import Revolver
import time

def delay_print(text, delay=0.5):
    # Define a function to creating a line-by-line pop-up effect
    print(text)
    time.sleep(delay)

def prompt_input(prompt, valid_responses):
    while True:
        response = input(prompt).strip().lower()
        if response == "quit":
            print("\nYou concede! Let's meet again.")
            exit()
        if response in valid_responses:
            return response
        else:
            delay_print(f"Invalid input, please enter {', '.join(valid_responses)}。")

def main():
    delay_print("Welcome to Blackjack of Death!\n", delay=0.5)
    player_revolver = Revolver()
    dealer_revolver = Revolver()
    
    while True:
        deck = Deck()
        player_hand = [deck.draw(), deck.draw()]
        dealer_hand = [deck.draw(), deck.draw()]
        
        delay_print(f"\nNew Round!\n")
        delay_print(f"Your Starting Cards: {player_hand}, Devil's Card: {dealer_hand[0]}")
        
        hands_to_play = []
        if can_split(player_hand):
            choice = prompt_input("\nYour hands have the same points, Split? (yes/no): ", ["yes", "no"])
            if choice == "yes":
                hand1 = [player_hand[0], deck.draw()]
                hand2 = [player_hand[1], deck.draw()]
                hands_to_play = [hand1, hand2]
                delay_print(f"Split: Hand1: {hand1}, Hand2: {hand2}")
            else:
                hands_to_play = [player_hand]
        else:
            hands_to_play = [player_hand]
        
        player_bust_count = 0
        for idx, hand in enumerate(hands_to_play, start=1):
            while True:
                score = calculate_score(hand)
                delay_print(f"\nNow {'Hand'+str(idx) if len(hands_to_play)>1 else 'Your Hand'} {hand}, Now you got: {score}")
                if five_card_charlie(hand):
                    delay_print("Five Dragon! So Lucky!")
                    break
                if is_bust(hand):
                    delay_print("You Bust!!!!")
                    player_bust_count += 1
                    break
                action = prompt_input("\nChoose your action:(hit/stand) ", ["hit", "stand"])
                if action == "hit":
                    card = deck.draw()
                    hand.append(card)
                    delay_print(f"You got {card}。")
                elif action == "stand":
                    delay_print("You don't want it! Leave it to luck!!!")
                    break
        
        if player_bust_count == len(hands_to_play):
            dealer_score = calculate_score(dealer_hand)
            delay_print("\nYou all bust! Devil smugly watches and says: I don't need more cards!")
        else:
            delay_print(f"\nDevil turns over card: {dealer_hand}, point is {calculate_score(dealer_hand)}")
            while calculate_score(dealer_hand) < 17:
                card = deck.draw()
                dealer_hand.append(card)
                delay_print(f"Devil got: {card}, Now is: {calculate_score(dealer_hand)}")
                if is_bust(dealer_hand):
                    delay_print("No!!! I just Bust!!!")
                    break

        shots_player = 0
        shots_dealer = 0
        
        dealer_score = calculate_score(dealer_hand)
        for idx, hand in enumerate(hands_to_play, start=1):
            hand_score = calculate_score(hand)
            delay_print(f"{'No.'+str(idx)+' Hand' if len(hands_to_play)>1 else ''}", delay=0.4)

            if is_bust(hand):
                delay_print("Player Bust!")
                shots_player += 1

            elif is_bust(dealer_hand):
                delay_print("Devil Bust!")
                shots_dealer += 1

            elif five_card_charlie(hand):
                delay_print("Five Dragon! Player Wins!")
                shots_dealer += 1

            else:
                if hand_score > dealer_score:
                    delay_print(f"Player got: {hand_score} is higher than Devil's {dealer_score}, Player wins!")
                    shots_dealer += 1
                elif hand_score < dealer_score:
                    delay_print(f"Devil's {dealer_score} is higher than Player got {hand_score}, Devil Wins!")
                    shots_player += 1
                else:
                    delay_print(f"You got same point:({hand_score}), Tie!")

        game_over = False

        for i in range(shots_player):
            delay_print("\nPlayer pulls the revolver trigger...\n", delay=0.6)
            time.sleep(2)
            if player_revolver.pull_trigger():
                delay_print("\nBang! \nHeadshot! \nYou're dead! \nGame over.")
                game_over = True
                break
            else:
                delay_print("\nKa-ching! \nMissed! \nGood luck with that. \nYou can go on.\n")
        if game_over:
            break
        
        for i in range(shots_dealer):
            delay_print("\nDevil pulls the revolver trigger...\n", delay=0.6)
            time.sleep(2)
            if dealer_revolver.pull_trigger():
                delay_print("\nBang! \nHeadshot! \nDevil is dead! \nYou Win! Game over.")
                game_over = True
                break
            else:
                delay_print("\nKa-ching! Missed. Shame...\n")
        if game_over:
            break

    delay_print("\nThanks for playing!", delay=0.5)

if __name__ == "__main__":
    main()
