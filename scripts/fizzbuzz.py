import sys

for i in range(1, 21):
    if i % 15 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)

# A non-zero exit code makes the Jenkins stage fail, so a script's
# pass/fail result shows up in the build. Uncomment to test a failure:
# sys.exit(1)
