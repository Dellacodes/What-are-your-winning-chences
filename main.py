total_balls = 10
white_balls = 3

probability_second_white_given_first_white = white_balls / total_balls

print(f"Total balls: {total_balls}")
print(f"White balls: {white_balls}")
print(f"\nP(2nd ball is white | 1st ball is white) = {white_balls}/{total_balls} = {probability_second_white_given_first_white}")
print(f"Probability: {probability_second_white_given_first_white * 100:.1f}%")