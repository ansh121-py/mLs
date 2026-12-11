alert("js loaded v1");
const button = document.getElementById("button");
const audio = document.getElementById("audio")

button.addEventListener("click", () => {
    audio.src = "https://mLs.mistrystudio.me/api/music/?song_id=TkgDHsvxhloo"
    audio.load
    audio.play
})