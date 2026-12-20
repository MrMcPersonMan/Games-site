//spaceLib.js
//Objects for probe game


function Fly(){
    tFly = new Sprite(scene, "resources/meteor.png", 20, 20);
    tFly.setSpeed(10);
    tFly.wriggle = function(){
        //change direction by some random amount
        newDir = (Math.random() * 70) - 35;
        this.changeAngleBy(newDir);
    } // end wriggle
    tFly.reset = function(){
        //set new random position
        newX = Math.random() * this.cWidth;
        newY = Math.random() * this.cHeight;
        this.setPosition(newX, newY);
    } // end reset
    tFly.reset();
    return tFly;
} // end Fly

function Frog(){
    tFrog = new Sprite(scene, "resources/probe.png", 45, 28);
    tFrog.maxSpeed = 15;
    tFrog.minSpeed = -10;
    tFrog.setSpeed(0);
    tFrog.setAngle(0);
    tFrog.checkKeys = function(){
        if (keysDown[K_LEFT]){
            this.changeAngleBy(-7);
        } // end if
        if (keysDown[K_RIGHT]){
            this.changeAngleBy(7);
        } // end if
        if (keysDown[K_UP]){
            this.changeSpeedBy(1.5);
            if (this.speed > this.maxSpeed){
                this.setSpeed(this.maxSpeed);
            } // end if
        } // end if
        if (keysDown[K_DOWN]){
            this.changeSpeedBy(-1.5);
            if (this.speed < this.minSpeed){
                this.setSpeed(this.minSpeed);
            } // end if
        } // end if
    } // end checkKeys
    
    return tFrog;
} // end setupFrog
