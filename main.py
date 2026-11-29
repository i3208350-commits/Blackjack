import functions.functions as f


def munu():
    print("=== Blackjack ===")
    while True:
        package_ready=f.creating_package()
        your,total,computer,total_computer=f.drawing_cards(package_ready)
        your,total=f.hit_or_stop(package_ready,your,total)
        if total>21:
            print("You went over 21, computer won.")
            break
        computer,total_computer=f.hit_computer(package_ready,computer,total_computer)
        if total_computer>21:
                    print("computer went over 21, You won.")
                    break
        f.printi(total,total_computer)
        break




munu()