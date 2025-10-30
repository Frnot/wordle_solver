def main():
    full_word_list = []
    with open("wordle_word_list.txt") as f:
        full_word_list = [line.rstrip('\n') for line in f]
    word_list = full_word_list

    attempt = 1
    while True:
        word = calc_best_word(attempt)
        print(f"Attempt {attempt}: {word}")

        # characters in target at current position
        crp = input("Enter green letters:")
        crp = [c.upper() for c in list(crp.replace(" ", ""))]
        for c in crp:
            if c not in word:
                print(f"{c} not in {word}")
                continue
        match_pos = [(i,char) for i, char in enumerate(word) if char in crp]
        
        # characters in target but not at current position
        cwp = input("Enter yellow letters:")
        cwp = [c.upper() for c in list(cwp.replace(" ", ""))]
        for c in cwp:
            if c not in word:
                print(f"{c} not in {word}")
                continue
        match_notpos = [(i,char) for i, char in enumerate(word) if char in cwp]

        # characters not in target
        no_match = [char for char in word if char not in crp and char not in cwp]


        # generate candidate word list
        candidate_word_list = []
        for cw in word_list:
            dq = False
            # match position
            for idx, char in match_pos:
                if cw[idx] != char:
                    dq = True
                    break
            if dq:
                continue

            # match not position
            for idx, char in match_notpos:
                if char not in cw or cw[idx] == char:
                    dq = True
                    break
            if dq:
                continue

            # not match
            for char in no_match:
                if char in cw:
                    dq = True
                    break
            if dq:
                continue

            candidate_word_list.append(cw)

        print(candidate_word_list)
        word_list = candidate_word_list
        attempt += 1



def calc_best_word(itr):
    if itr == 1:
        return "CANOE"
    if itr == 2:
        return "TIRLS"


if __name__ == "__main__":
    main()
