# Site — the store index is a subset, and say so

## The claim that needed care
The site said "10 apps ship releases", and separately the store index carries 5. Both numbers
are true, but read together they look like a contradiction, and a visitor who opens the store
and counts five will conclude the site inflated something.

## The fix
One sentence on the apps page and one on the home page:

> A GitHub release and a place in the store index are different things: the index is the smaller
> list of apps that have passed the release check, and its current contents are the honest count.

with a link to `index-v1.json`, so the number is checkable rather than asserted.

No hardcoded number: a count written by hand is the thing that goes stale first, and this page
has already been through that twice.

## Push
```powershell
$ErrorActionPreference = "Continue"
$zip = "$HOME\Downloads\nijatva-site-subset.zip"
if (Test-Path "$HOME\Downloads\sfx") { Remove-Item "$HOME\Downloads\sfx" -Recurse -Force }
Expand-Archive $zip "$HOME\Downloads\sfx" -Force
cd $HOME\wf; git pull --rebase
Copy-Item "$HOME\Downloads\sfx\sfx\*" "$HOME\wf\" -Recurse -Force
git status --short
git add -A; git commit -m "site: the store index is a subset, and links to itself"; git push
```

(The site clone is `$HOME\wf`; clone it first if needed:
`git clone https://github.com/nijatva/nijatva.github.io.git wf`.)
