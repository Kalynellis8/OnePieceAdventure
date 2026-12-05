const canvas = document.getElementById("gameCanvas");
const ctx = canvas.getContext("2d");

const luffyImage = new Image();
luffyImage.src = "luffy.jpg";
luffyImage.onload = function() {
    console.log("Luffy loaded");
};

luffyImage.onerror = function() {
    console.log("Luffy FAILED to load");
};

let player = {
    x: 300,
    y: 100, 
    width: 80,
    height: 80,
    speed: 5
};


let keys = {};

let obstacles = [];

let bonuses = [];

let obstacleSpeed = 4;

let score = 0;

let gameOver = false;

document.addEventListener("keydown", function(event) {
    keys[event.key] = true;

    if(gameOver && event.key.toLowerCase() === "r") {
        restartGame();
    }
});

document.addEventListener("keyup", function(event) {
    keys[event.key] = false;
});

function movePlayer() {
    
    if(keys["ArrowUp"]) {
        player.y -= player.speed;
    }

    if(keys["ArrowDown"]) {
        player.y += player.speed;
    }

    if(keys["ArrowLeft"]) {
        player.x -= player.speed;
    }

    if(keys["ArrowRight"]) {
        player.x += player.speed;
    }
}
function drawPlayer(){ 
   ctx.drawImage(
       luffyImage,
       player.x,
       player.y,
       player.width,
       player.height
    );
}
function drawObstacles() {
    ctx.fillStyle = "gold";

    console.log("Obstacles:", obstacles.length);

    for(let i = 0; i < obstacles.length; i++) {
        ctx.fillRect(
            obstacles[i].x,
            obstacles[i].y,
            obstacles[i].width,
            obstacles[i].height
        );
    }
}

function drawGame() {

    // draw player 

    ctx.fillStyle = "red";
    ctx.font = "30px Arial";
    ctx.fillText("Score: " + Math.floor(score),20,40); 
}

function spawnObstacles() {

    for(let i = 0; i < 3; i++) {

         obstacles.push({
        x: 700 + (i * 100),
        y: Math.random() * (canvas.height - 50),
        width: 50,
        height: 50,
        speed: obstacleSpeed
     });
}
}

function spawnBonuses() {

    bonuses.push({
        x: 700,
        y: Math.random() * (canvas.height - 40),
        width: 40,
        height: 40,
        speed: 3
    });
}

function drawBonuses() {

    ctx.fillStyle = "purple";

    for(let i =0; i < bonuses.length; i++) {

        ctx.fillRect(
            bonuses[i].x,
            bonuses[i].y,
            bonuses[i].width,
            bonuses[i].height
        
        )
    }
}

function moveBonuses() {

    for(let i =0; i < bonuses.length; i++) {

        bonuses[i].x -= bonuses[i].speed;
    }
} 
function moveObstacles() {

    for(let i = 0; i < obstacles.length; i++) {

        obstacles[i].x -= obstacleSpeed;

                if(obstacles[i].x +
            obstacles[i].width < 0) {
                        obstacles.splice(i,1);
            }

        
    }
}
function checkCollisions() {

    // Obstacle collisions
    for(let i = 0; i < obstacles.length; i++) {

        if(
            player.x < obstacles[i].x + obstacles[i].width &&
            player.x + player.width > obstacles[i].x &&
            player.y < obstacles[i].y + obstacles[i].height &&
            player.y + player.height > obstacles[i].y
        ) {
            gameOver = true;
            console.log("GAME OVER");
        }
    }

    // Bonus collisions
    for(let i = bonuses.length - 1; i >= 0; i--) {

        if(
            player.x < bonuses[i].x + bonuses[i].width &&
            player.x + player.width > bonuses[i].x &&
            player.y < bonuses[i].y + bonuses[i].height &&
            player.y + player.height > bonuses[i].y
        ) {

            score += 10;

            bonuses.splice(i, 1);

            console.log("BONUS COLLECTED!");
        }
    }
}

function restartGame() {

    player.x =300;
    player.y = 100;

    obstacles = [];
    bonuses = [];

    score = 0;
    obstacleSpeed = 4;

    gameOver = false;

    requestAnimationFrame(gameLoop);
}

function gameLoop() {


    if(gameOver) {

        ctx.fillStyle = "black";

    ctx.fillRect(0,0,canvas.width,canvas.height);

         ctx.fillStyle = "white";
         ctx.font = "50px Arial";
         ctx.fillText("GAME OVER",180,200);

         ctx.font = "30px Arial";
         ctx.fillText("Final Score:" + score, 220, 260);

         ctx.fillText("Press R to Restart", 180, 320);
        return;
    }
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    
    movePlayer();

    moveObstacles();

    moveBonuses();

    checkCollisions();

    drawPlayer();

    drawBonuses();

    drawObstacles();

    drawGame();

    requestAnimationFrame(gameLoop);

}

function updateGame() {

    score += 0.1;
}


setInterval(spawnObstacles, 5000);
setInterval(spawnBonuses, 7000);

setInterval(function() {

    score ++;

    if(score === 10) {
        obstacleSpeed = 5;
        console.log("Difficulty Increased!");
    }

    if(score === 20) {
        obstacleSpeed = 6;
        console.log("Difficulty Increased!");
    }

    if(score === 30) { 
        obstacleSpeed = 7;
        console.log("Difficulty Increased!");
    }

}, 1000);

gameLoop();

