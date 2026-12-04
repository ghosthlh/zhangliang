#!/bin/zsh
dl() { # dl <output> <url>
  for t in 1 2 3 4; do
    curl -sL --max-time 30 -A "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)" -o "$1" "$2"
    if [ -s "$1" ] && file "$1" | grep -qE "JPEG|WebP|PNG"; then return 0; fi
    sleep 2
  done
  echo "FAIL: $1"
}
dl d01.jpg "https://images.unsplash.com/photo-1516684732162-798a0062be99?auto=format&fit=crop&w=480&q=60"
dl d02.jpg "https://images.unsplash.com/photo-1476718406336-bb5a9690ee2a?auto=format&fit=crop&w=480&q=60"
dl d03.jpg "https://images.unsplash.com/photo-1604152135912-04a022e23696?auto=format&fit=crop&w=480&q=60"
dl d04.jpg "https://images.unsplash.com/photo-1596797038530-2c107229654b?auto=format&fit=crop&w=480&q=60"
dl d05.jpg "https://images.unsplash.com/photo-1626074353765-517a681e40be?auto=format&fit=crop&w=480&q=60"
dl d06.jpg "https://images.unsplash.com/photo-1618449840665-9ed50feb234c?auto=format&fit=crop&w=480&q=60"
dl d07.jpg "https://upload.wikimedia.org/wikipedia/commons/thumb/3/30/Bowl_of_Vietnamese_bun_rieu_soup_with_tomato.jpg/960px-Bowl_of_Vietnamese_bun_rieu_soup_with_tomato.jpg"
dl d08.jpg "https://upload.wikimedia.org/wikipedia/commons/thumb/f/f7/Shiitake_%28Lentinula_edodes%29_secos_2014-07-09_14-43.jpg/960px-Shiitake_%28Lentinula_edodes%29_secos_2014-07-09_14-43.jpg"
dl d09.jpg "https://images.unsplash.com/photo-1491002052546-bf38d1863338?auto=format&fit=crop&w=480&q=60"
