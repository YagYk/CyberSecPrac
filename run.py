import sys

def main():
    if len(sys.argv)!=3:
        print("Usage: python run.py <arg1> <arg2>")
        sys.exit(1)
        
    arg1 = sys.argv[1]
    arg2 = sys.argv[2]
    
    try:
        with open(arg1, "r") as f:
            lines = f.readlines()
            
        reversed_lines = [line.strip()[::-1]+"\n" for line in lines]
        
        with open(arg2, "w") as f:
            lines = f.writelines(reversed_lines)
        print(f"Reversed lines written to {arg2}    successfully.")
        
    except FileNotFoundError:
        print(f"Error: File {arg1} not found.")
        
if __name__ == "__main__":
    main()