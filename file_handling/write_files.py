#"w" - Write

with open("2.txt", "a") as f:
  f.write("Now the file has more content!")


  with open("2.txt") as f:
    print(f.read())