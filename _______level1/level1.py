import itertools
one_line = []
with open('level1_5.in') as reader :
    nb = reader.readline()
    for line in reader.readlines():
        one_line.append(line) # remove the trailing newline character
        
        letter = list(itertools.chain.from_iterable(one_line))
        with open('level1_5.out', 'a')as writer:
            w = line.count("W")
            s = line.count("S")
            d = line.count("D")
            a = line.count("A")
            # print(w,d,s,a)
            result = f"{w} {d} {s} {a}\n"
            
            writer.write(str(result))


    
