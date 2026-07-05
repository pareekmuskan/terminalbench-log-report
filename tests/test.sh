# #!/bin/bash
# mkdir -p /logs/verifier
# # pytest is baked into the environment image (environment/Dockerfile).
# pytest /tests/test_outputs.py -rA

# if [ $? -eq 0 ]; then
#   echo 1 > /logs/verifier/reward.txt
# else
#   echo 0 > /logs/verifier/reward.txt
# fi



# corrected one 

#!/bin/bash

# mkdir -p /logs/verifier

# pytest /tests/test_outputs.py -rA

# if [ $? -eq 0 ]; then
#     echo 1 > /logs/verifier/reward.txt
# else
#     echo 0 > /logs/verifier/reward.txt
# fi


#debug

#!/bin/bash

# mkdir -p /logs/verifier

# pytest --help > /logs/verifier/pytest_help.txt

# echo 1 > /logs/verifier/reward.txt


# final 
#!/bin/bash
set -e

mkdir -p /logs/verifier

if pytest /tests/test_outputs.py \
    --ctrf=/logs/verifier/ctrf.json
then
    echo 1 > /logs/verifier/reward.txt
else
    echo 0 > /logs/verifier/reward.txt
fi