#!/bin/bash 
set -euo pipefail

rm -rf insiteproject.github.io/
export GIT_SSH_COMMAND='ssh -i ~/.ssh/insiteproject'
#source ~/.bash_aliases
function gitconfiginsite() {
    git config user.name "insiteproject" && git config user.email "233637676+insiteproject@users.noreply.github.com"
}

git clone git@github.com:insiteproject/insiteproject.github.io.git
cd insiteproject.github.io
git reset --hard 7b0c0f38d31d56ab05fe991994598de8089bc290
cp -r ../website/* .
git add .
gitconfiginsite
git commit -am "Automated website update"
git push --force
