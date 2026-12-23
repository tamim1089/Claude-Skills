# {{NAME}}: log

One line for each thing that happened: a test with its result, a decision, a failure, a thing started or stopped. Take the time from the clock, never type it by hand:

    echo "- $(date '+%Y-%m-%d %H:%M') what happened, with the number and the file" >> {{PLAN}}/LOG.md

- {{DATE}} project folder made
