#!/bin/zsh
dl() { # dl <name> <id> <w>
  local out="../img/$1.jpg"
  [ -s "$out" ] && { echo "skip $1"; return; }
  for t in 1 2 3 4 5; do
    curl -sL --max-time 40 -o "$out" "https://images.unsplash.com/photo-$2?auto=format&fit=crop&w=$3&q=78"
    if [ -s "$out" ] && file "$out" | grep -q JPEG && [ $(stat -f%z "$out") -gt 20000 ]; then echo "ok $1 $(stat -f%z $out)"; return; fi
    sleep 2
  done
  echo "FAIL $1"
}
dl hero-bowl 1569718212165-3a8278d5f624 1600
dl soup-mala 1555126634-323283e090fa 1200
dl soup-kinoko 1547592166-23ac45744acd 1200
dl soup-hakutang 1582878826629-29b7ad1cdc43 1200
dl soup-golden 1476718406336-bb5a9690ee2a 1200
dl soup-tomato 1604152135912-04a022e23696 1200
dl soup-tomyam 1596797038530-2c107229654b 1200
dl soup-xiangguo 1504674900247-0877df9cc836 1200
dl seasonal-banmen 1526318896980-cf78c088247c 1200
dl veggie-bowl 1540420773420-3366772f4999 1200
dl ingredients-board 1466637574441-749b8f19452f 1200
dl ingredients-market 1488459716781-31db52582fe9 1200
dl steamers 1563245372-f21724e3856d 1200
dl bowl-bright 1490645935967-10de6ba17061 1000
dl bowl-colorful 1540189549336-e6e99c3679fe 1000
dl kitchen-prep 1556910103-1c02745aae4d 1200
dl table-sharing 1424847651672-bf20a4b0982b 1200
dl team-outdoor 1529156069898-49953e39b3ac 1200
dl icecream 1497034825429-c343d7c6a68f 1000
dl interior-bright 1555396273-367ea4eb4db5 1200
dl interior-wood 1552566626-52f8b828add9 1200
dl storefront-japan 1480796927426-f609979314bd 1200
dl japan-torii 1492571350019-22de08371fd3 1200
