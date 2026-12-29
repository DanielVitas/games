/*
 * Platformer (2017) - browser port.
 *
 * The original is a Java/Swing program written by Daniel Vitas in March-April 2017
 * (school project for computer science). This file is a line-by-line translation
 * of that Java source to JavaScript, made in 2026 so the game can run in a browser.
 * Class, method and variable names follow the original (including spelling).
 *
 * Differences from the original:
 *  - The original runs Falling, Gravity, Move, UserReaction and Frame as five
 *    separate threads, each sleeping 1000/60 ms per loop. Here they run one after
 *    another inside a single 60 Hz tick.
 *  - Animations were threads with Thread.sleep(delay); here the frame is computed
 *    from the clock.
 *  - resources/backgrounds/clearsky.png (a 10000 x 10000 single-colour bitmap,
 *    300 MB) is drawn as a filled rectangle of the same colour and size.
 *  - Where the Java code relied on a ConcurrentModificationException to leave a
 *    loop after removing an element, the loop is left with `break`.
 */
(function () {
  'use strict';

  // ---------------------------------------------------------------- Vector
  function Vector(a, b) {
    if (a instanceof Vector) { this.angle = a.angle; this.force = a.force; }
    else { this.angle = a; this.force = b; }
  }
  Vector.prototype.getForce = function () { return this.force; };
  Vector.prototype.getAngle = function () { return this.angle; };
  Vector.prototype.add = function (vector) {
    this.validate();
    vector.validate();
    var vector1, vector2;
    if (this.getAngle() > vector.getAngle()) { vector1 = vector; vector2 = this; }
    else { vector1 = this; vector2 = vector; }
    var x = vector2.getAngle() - vector1.getAngle();
    if (x % (2 * Math.PI) === 0) return new Vector(vector1.getAngle(), vector1.getForce() + vector2.getForce());
    if (x % Math.PI === 0) return new Vector(vector1.getAngle(), vector1.getForce() - vector2.getForce());
    if (vector2.getForce() === 0) return vector1;
    if (vector1.getForce() === 0) return vector2;
    var x1 = Math.atan(Math.sin(x) / (vector1.force / vector2.force + Math.cos(x)));
    var force = vector2.force * Math.sin(x) / Math.sin(x1);
    var angle = x1 + vector1.angle;
    return new Vector(angle, force);
  };
  Vector.prototype.split = function () {
    var vector1, vector2;
    if (Math.cos(this.getAngle()) >= 0) vector1 = new Vector(0, Math.cos(this.getAngle()) * this.force);
    else vector1 = new Vector(Math.PI, -Math.cos(this.getAngle()) * this.force);
    if (Math.sin(this.getAngle()) >= 0) vector2 = new Vector(Math.PI / 2, Math.sin(this.getAngle()) * this.force);
    else vector2 = new Vector(Math.PI * 3 / 2, -Math.sin(this.getAngle()) * this.force);
    return [vector1, vector2];
  };
  Vector.prototype.validate = function () {
    if (this.force < 0) { this.force = -this.force; this.angle += Math.PI; }
    while (this.angle < 0) this.angle += 2 * Math.PI;
    while (this.angle >= 2 * Math.PI) this.angle += -2 * Math.PI;
  };

  // ---------------------------------------------------------------- shapes
  function Rectangle(x, y, width, height, multiplier, frictionK) {
    this.coordinateX = x; this.coordinateY = y;
    this.multiplier = multiplier === undefined ? 0.0 : multiplier;
    this.frictionK = frictionK === undefined ? 0.0 : frictionK;
    this.adhesionK = 0.0;
    this.width = width; this.height = height;
  }
  Rectangle.prototype.getX = function () { return Math.trunc(this.coordinateX); };
  Rectangle.prototype.getY = function () { return Math.trunc(this.coordinateY); };

  // ---------------------------------------------------------------- functions
  function Point(x, y) {
    if (x instanceof Point) { this.x = x.x; this.y = x.y; } else { this.x = x; this.y = y; }
  }
  // LinearFunction(Point, Vector) - "specially designed for FutureCollision"
  function LinearFunction(point, vector) {
    var point1 = new Point(point);
    var point2 = new Point(Math.cos(vector.angle) * vector.force + point1.x, -Math.sin(vector.angle) * vector.force + point1.y);
    this.k = (point1.y - point2.y) / (point1.x - point2.x);
    this.n = point1.y - point1.x * this.k;
  }
  LinearFunction.prototype.calculateY = function (x) { return this.k * x + this.n; };
  LinearFunction.prototype.calculateX = function (y) { return (y - this.n) / this.k; };
  LinearFunction.prototype.above = function (point) { return point.y < this.calculateY(point.x); };

  // ---------------------------------------------------------------- Animation
  function Animation(targetImage, delay, repeat, imagePaths) {
    this.strings = imagePaths;
    this.imageInstance = targetImage;
    this.delay = delay;
    this.repeat = repeat; // 0 for loop (the only value used)
    this.started = null;
    this.stopped = false;
  }
  Animation.prototype.play = function () { if (this.started === null) this.started = Date.now(); this.stopped = false; };
  Animation.prototype.stop = function () { this.stopped = true; };
  Animation.prototype.update = function () {
    if (this.started === null || this.stopped) return;
    var i = Math.floor((Date.now() - this.started) / this.delay) % this.strings.length;
    this.imageInstance.image = this.strings[i];
  };

  // ---------------------------------------------------------------- GameObject
  function GameObject() {
    this.drawing = { coordinateX: 0, coordinateY: 0, image: { image: null } };
    this.properties = { hitable: false, fixed: false, mass: 0 };
    this.vector = new Vector(0, 0);
    this.hitboxes = [];
    this.bottom = [];
    this.animations = {};
    this.currentAnimation = null;
    this.width = 0; this.height = 0;
  }
  GameObject.prototype.animate = function (key) {
    if (this.currentAnimation !== null) this.currentAnimation.stop();
    this.currentAnimation = this.animations[key];
    if (this.animations[key]) this.animations[key].play();
    else console.log('404 Animation not found under key: ' + key);
  };
  GameObject.prototype.push = function (vector, object) {
    var actualVector = new Vector(vector);
    actualVector.force = vector.force * object.getMass() / this.getMass();
    if (!this.properties.fixed) this.addVector(actualVector);
    this.damage(actualVector.force * object.getMass());
  };
  GameObject.prototype.damage = function (force) { };
  GameObject.prototype.getX = function () { return Math.trunc(this.drawing.coordinateX); };
  GameObject.prototype.getY = function () { return Math.trunc(this.drawing.coordinateY); };
  GameObject.prototype.setX = function (x) { this.drawing.coordinateX = x; };
  GameObject.prototype.setY = function (y) { this.drawing.coordinateY = y; };
  GameObject.prototype.addX = function (x) { this.drawing.coordinateX += x; };
  GameObject.prototype.addY = function (y) { this.drawing.coordinateY += y; };
  GameObject.prototype.addVector = function (vector) { this.vector = this.vector.add(vector); };
  GameObject.prototype.getMass = function () { return this.properties.mass; };

  var RUNNING = ['resources/persons/maincharacter/animations/running/0.png', 'resources/persons/maincharacter/animations/running/1.png', 'resources/persons/maincharacter/animations/running/2.png', 'resources/persons/maincharacter/animations/running/1.png'];
  var CLOUDY = [0, 1, 2, 3, 4, 5, 6, 7].map(function (i) { return 'resources/backgrounds/animations/cloudy/' + i + '.bmp'; });

  function Person(x, y) { // abstract in the original
    var o = new GameObject();
    o.setX(x); o.setY(y);
    o.properties.hitable = true;
    o.properties.fixed = false;
    o.properties.mass = 100;
    o.width = 50; o.height = 100;
    o.hitboxes = [new Rectangle(0, 0, 50, 100)];
    o.bottom = [new Rectangle(0, 100, 50, 1)];
    return o;
  }
  function MainCharacter(x, y) {
    var o = Person(x, y);
    o.drawing.image.image = 'resources/persons/maincharacter/afb.png';
    o.speed = 3.0;
    o.jumpForce = 6.0;
    o.lives = 3;
    o.animations.running = new Animation(o.drawing.image, 50, 0, RUNNING);
    return o;
  }
  function Tile(x, y, width, height) { // abstract in the original
    var o = new GameObject();
    o.setX(x); o.setY(y);
    o.properties.hitable = true;
    o.properties.fixed = true;
    o.properties.mass = 100;
    o.width = width; o.height = height;
    o.hitboxes = [new Rectangle(0, 0, width, height, 1, 0.01)];
    o.bottom = [new Rectangle(0, height, width, 1)];
    return o;
  }
  function TestTile(x, y) {
    var o = Tile(x, y, 50, 100);
    o.drawing.image.image = 'resources/tiles/tile.png';
    o.animations.running = new Animation(o.drawing.image, 50, 0, RUNNING);
    return o;
  }
  function BasicBackground(x, y) {
    var o = new GameObject();
    o.setX(x); o.setY(y);
    o.properties.hitable = false;
    o.properties.fixed = true;
    o.drawing.image.image = 'resources/backgrounds/clearsky.png';
    o.animations.cloudy = new Animation(o.drawing.image, 500, 0, CLOUDY);
    return o;
  }
  function Weather(x, y) {
    var o = new GameObject();
    o.setX(x); o.setY(y);
    o.properties.hitable = false;
    o.properties.fixed = true;
    o.drawing.image.image = 'resources/backgrounds/clearsky.png';
    o.animations.cloudy = new Animation(o.drawing.image, 500, 0, CLOUDY);
    return o;
  }

  // ---------------------------------------------------------------- World / GameVariables
  function World(x, y) {
    this.hitable = []; this.fixed = []; this.dinamic = []; this.falling = []; this.everything = [];
    this.coordinateX = x; this.coordinateY = y;
  }
  World.prototype.add = function (object, list) { if (list.indexOf(object) < 0) list.push(object); };
  World.prototype.remove = function (object, list) { var i = list.indexOf(object); if (i >= 0) list.splice(i, 1); };
  World.prototype.getX = function () { return this.coordinateX; };
  World.prototype.getY = function () { return this.coordinateY; };

  function GameVariables() {
    this.world = new World(0, 0);
    this.gameStates = { gameState: 'GAME', menu: 'MAIN' };
    this.mainCharacter = null;
    this.createTestLevel();
  }
  GameVariables.prototype.add = function (gameObject) {
    this.world.everything.push(gameObject);
    if (gameObject.properties.hitable) this.world.hitable.push(gameObject);
    if (gameObject.properties.fixed) this.world.fixed.push(gameObject);
    else this.world.dinamic.push(gameObject);
  };
  GameVariables.prototype.createTestLevel = function () {
    var i;
    this.add(BasicBackground(-500, -600));
    var weather = Weather(0, 0);
    this.add(weather);
    this.mainCharacter = MainCharacter(802, 400);
    for (i = 0; i < 5000; i++) this.add(TestTile(100, -400 - i * 100));
    this.add(this.mainCharacter);
    weather.animate('cloudy');
    this.mainCharacter.animate('running');
    this.add(MainCharacter(100, 150));
    this.add(TestTile(100, 400));
    this.add(TestTile(150, 400));
    this.add(TestTile(200, 400));
    this.add(TestTile(250, 400));
    this.add(TestTile(300, 400));
    this.add(TestTile(350, 400));
    this.add(TestTile(400, 450));
    this.add(TestTile(450, 500));
    this.add(TestTile(500, 500));
    this.add(TestTile(550, 500));
    this.add(TestTile(600, 500));
    this.add(TestTile(650, 500));
    this.add(TestTile(700, 500));
    this.add(TestTile(750, 500));
    this.add(TestTile(800, 500));
    this.add(TestTile(850, 500));
    this.add(TestTile(900, 500));
    this.add(TestTile(950, 500));
    this.add(TestTile(300, 300));
    this.add(MainCharacter(700, 400));
    this.add(MainCharacter(601, 400));
  };

  // ---------------------------------------------------------------- collision
  function BottomCollision(gameVariables) { this.gameVariables = gameVariables; }
  BottomCollision.prototype.touchingObjects = function (object) {
    var list = [], hit = this.gameVariables.world.hitable;
    for (var t = 0; t < hit.length; t++) {
      var target = hit[t];
      for (var r = 0; r < object.bottom.length; r++) {
        var rectangle = object.bottom[r];
        for (var s = 0; s < target.hitboxes.length; s++) {
          var shape = target.hitboxes[s];
          if ((object.getY() + rectangle.getY()) < (target.getY() + shape.getY() + shape.height))
            if ((object.getX() + rectangle.getX() + rectangle.width) > (target.getX() + shape.getX()))
              if ((object.getY() + rectangle.getY() + rectangle.height) > (target.getY() + shape.getY()))
                if ((object.getX() + rectangle.getX()) < (target.getX() + shape.getX() + shape.width))
                  list.push(target);
        }
      }
    }
    return list;
  };
  BottomCollision.prototype.touchingHitboxes = function (object) {
    var list = [], hit = this.gameVariables.world.hitable;
    for (var t = 0; t < hit.length; t++) {
      var target = hit[t];
      for (var r = 0; r < object.bottom.length; r++) {
        var rectangle = object.bottom[r];
        for (var s = 0; s < target.hitboxes.length; s++) {
          var shape = target.hitboxes[s];
          if ((object.getY() + rectangle.getY()) < (target.getY() + shape.getY()) + shape.height)
            if ((object.getX() + rectangle.getX() + rectangle.width) > (target.getX() + shape.getX()))
              if ((object.getY() + rectangle.getY() + rectangle.height) > (target.getY() + shape.getY()))
                if ((object.getX() + rectangle.getX()) < (target.getX() + shape.getX() + shape.width))
                  list.push({ object: target, hitbox: shape });
        }
      }
    }
    return list;
  };

  function FutureCollision(gameVariables) {
    this.gameVariables = gameVariables;
    this.modifiedVector = null;
    this.n = 1;
  }
  FutureCollision.prototype.returnAdvancedUnit = function (object, vector) {
    var list = this.returnAllObjectsHit(object, vector);
    if (list.length === 0) return null;
    this.modifiedVector = vector;
    return this.filterFirstTouched(list, object, vector);
  };
  FutureCollision.prototype.filterFirstTouched = function (list, object, vector) {
    if (list.length > 1) {
      if (this.n > 10) { this.n = 1; return list[0]; }
      this.modifiedVector.force += -vector.force / Math.pow(2, this.n);
      this.n++;
      return this.filterFirstTouched(this.returnAllObjectsHit(object, this.modifiedVector), object, vector);
    } else if (list.length === 0) {
      if (this.n > 20) {
        this.n = 1;
        var l = this.returnAllObjectsHit(object, vector);
        return l.length ? l[0] : null; // IndexOutOfBoundsException -> null
      }
      this.modifiedVector.force += vector.force / Math.pow(2, this.n);
      this.n++;
      return this.filterFirstTouched(this.returnAllObjectsHit(object, this.modifiedVector), object, vector);
    } else {
      this.n = 1;
      return list[0];
    }
  };
  FutureCollision.prototype.returnAllObjectsHit = function (object, vectorPointer) {
    var list = [];
    var vector = new Vector(vectorPointer);
    vector.validate();
    if (Math.cos(vector.angle) >= 0) {
      if (Math.sin(vector.angle) <= 0) return this.bottomRight(object, vector, list);
      return this.topRight(object, vector, list);
    }
    if (Math.sin(vector.angle) <= 0) return this.bottomLeft(object, vector, list);
    return this.topLeft(object, vector, list);
  };
  function unit(object, hitbox1, target, hitbox2) {
    return { unit1: { object: object, hitbox: hitbox1 }, unit2: { object: target, hitbox: hitbox2 } };
  }
  function infinite(k) { return k === Infinity || k === -Infinity; }
  // returnAllObjectsHitMovingBottomRight
  FutureCollision.prototype.bottomRight = function (object, vector, list) {
    var hit = this.gameVariables.world.hitable;
    for (var a = 0; a < object.hitboxes.length; a++) {
      var hitbox1 = object.hitboxes[a];
      var x1 = object.getX() + hitbox1.getX(), y1 = object.getY() + hitbox1.getY();
      var lowerFunction = new LinearFunction(new Point(x1, y1 + hitbox1.height), vector);
      var upperFunction = new LinearFunction(new Point(x1 + hitbox1.width, y1), vector);
      for (var t = 0; t < hit.length; t++) {
        var target = hit[t];
        if (target !== object) for (var b = 0; b < target.hitboxes.length; b++) {
          var hitbox2 = target.hitboxes[b];
          var x2 = target.getX() + hitbox2.getX(), y2 = target.getY() + hitbox2.getY();
          if ((x1 + hitbox1.width + Math.cos(vector.angle) * vector.force) > x2)
            if (x1 < (x2 + hitbox2.width))
              if ((y1 + hitbox1.height - Math.sin(vector.angle) * vector.force) > y2)
                if (y1 < (y2 + hitbox2.height)) {
                  if (!infinite(lowerFunction.k)) {
                    if (lowerFunction.above(new Point(x2 + hitbox2.width, y2)))
                      if (!upperFunction.above(new Point(x2, y2 + hitbox2.height)))
                        list.push(unit(object, hitbox1, target, hitbox2));
                  } else list.push(unit(object, hitbox1, target, hitbox2));
                }
        }
      }
    }
    return list;
  };
  // returnAllObjectsHitMovingTopRight
  FutureCollision.prototype.topRight = function (object, vector, list) {
    var hit = this.gameVariables.world.hitable;
    for (var a = 0; a < object.hitboxes.length; a++) {
      var hitbox1 = object.hitboxes[a];
      var x1 = object.getX() + hitbox1.getX(), y1 = object.getY() + hitbox1.getY();
      var upperFunction = new LinearFunction(new Point(x1, y1), vector);
      var lowerFunction = new LinearFunction(new Point(x1 + hitbox1.width, y1 + hitbox1.height), vector);
      for (var t = 0; t < hit.length; t++) {
        var target = hit[t];
        if (target !== object) for (var b = 0; b < target.hitboxes.length; b++) {
          var hitbox2 = target.hitboxes[b];
          var x2 = target.getX() + hitbox2.getX(), y2 = target.getY() + hitbox2.getY();
          if ((x1 + hitbox1.width + Math.cos(vector.angle) * vector.force) > x2)
            if (x1 < (x2 + hitbox2.width))
              if ((y1 - Math.sin(vector.angle) * vector.force) < (y2 + hitbox2.height))
                if ((y1 + hitbox1.height) > y2) {
                  if (!infinite(lowerFunction.k)) {
                    if (lowerFunction.above(new Point(x2, y2)))
                      if (!upperFunction.above(new Point(x2 + hitbox2.width, y2 + hitbox2.height)))
                        list.push(unit(object, hitbox1, target, hitbox2));
                  } else list.push(unit(object, hitbox1, target, hitbox2));
                }
        }
      }
    }
    return list;
  };
  // returnAllObjectsHitMovingBottomLeft
  FutureCollision.prototype.bottomLeft = function (object, vector, list) {
    var hit = this.gameVariables.world.hitable;
    for (var a = 0; a < object.hitboxes.length; a++) {
      var hitbox1 = object.hitboxes[a];
      var x1 = object.getX() + hitbox1.getX(), y1 = object.getY() + hitbox1.getY();
      var lowerFunction = new LinearFunction(new Point(x1 + hitbox1.width, y1 + hitbox1.height), vector);
      var upperFunction = new LinearFunction(new Point(x1, y1), vector);
      for (var t = 0; t < hit.length; t++) {
        var target = hit[t];
        if (target !== object) for (var b = 0; b < target.hitboxes.length; b++) {
          var hitbox2 = target.hitboxes[b];
          var x2 = target.getX() + hitbox2.getX(), y2 = target.getY() + hitbox2.getY();
          if (x1 + hitbox1.width > x2)
            if ((x1 + Math.cos(vector.angle) * vector.force) < (x2 + hitbox2.width))
              if ((y1 + hitbox1.height - Math.sin(vector.angle) * vector.force) > y2)
                if (y1 < (y2 + hitbox2.height)) {
                  if (!infinite(lowerFunction.k)) {
                    if (lowerFunction.above(new Point(x2, y2)))
                      if (!upperFunction.above(new Point(x2 + hitbox2.width, y2 + hitbox2.height)))
                        list.push(unit(object, hitbox1, target, hitbox2));
                  } else list.push(unit(object, hitbox1, target, hitbox2));
                }
        }
      }
    }
    return list;
  };
  // returnAllObjectsHitMovingTopLeft
  FutureCollision.prototype.topLeft = function (object, vector, list) {
    var hit = this.gameVariables.world.hitable;
    for (var a = 0; a < object.hitboxes.length; a++) {
      var hitbox1 = object.hitboxes[a];
      var x1 = object.getX() + hitbox1.getX(), y1 = object.getY() + hitbox1.getY();
      var upperFunction = new LinearFunction(new Point(x1 + hitbox1.width, y1), vector);
      var lowerFunction = new LinearFunction(new Point(x1, y1 + hitbox1.height), vector);
      for (var t = 0; t < hit.length; t++) {
        var target = hit[t];
        if (target !== object) for (var b = 0; b < target.hitboxes.length; b++) {
          var hitbox2 = target.hitboxes[b];
          var x2 = target.getX() + hitbox2.getX(), y2 = target.getY() + hitbox2.getY();
          if ((x1 + hitbox1.width) > x2)
            if ((x1 + Math.cos(vector.angle) * vector.force) < (x2 + hitbox2.width))
              if ((y1 - Math.sin(vector.angle) * vector.force) < (y2 + hitbox2.height))
                if ((y1 + hitbox1.height) > y2) {
                  if (!infinite(lowerFunction.k)) {
                    if (lowerFunction.above(new Point(x2 + hitbox2.width, y2)))
                      if (!upperFunction.above(new Point(x2, y2 + hitbox2.height)))
                        list.push(unit(object, hitbox1, target, hitbox2));
                  } else list.push(unit(object, hitbox1, target, hitbox2));
                }
        }
      }
    }
    return list;
  };

  function Collide() { }
  Collide.prototype.move = function (object, vector) {
    object.addX(Math.cos(vector.angle) * vector.force);
    object.addY(-Math.sin(vector.angle) * vector.force);
  };
  Collide.prototype.advancedCollision = function (u) {
    var o1 = u.unit1.object, o2 = u.unit2.object, h1 = u.unit1.hitbox, h2 = u.unit2.hitbox;
    var vector = new Vector(o1.vector);
    vector.validate();
    var vectors = vector.split();
    var modifiedVector, d;
    if (this.returnTop(u, vector)) {
      o1.damage(vectors[1].force * o1.getMass());
      o2.push(vectors[1], o1);
      modifiedVector = new Vector(vector);
      if (Math.sin(modifiedVector.angle) > 0) {
        d = o1.drawing.coordinateY + h1.getY() * 1.0 - o2.drawing.coordinateY - h2.getY() * 1.0 - h2.height;
        modifiedVector.force = d / Math.sin(modifiedVector.angle);
      } else if (Math.sin(modifiedVector.angle) < 0) {
        d = o2.drawing.coordinateY + h2.getY() * 1.0 - o1.drawing.coordinateY - h1.getY() * 1.0 - h1.height;
        modifiedVector.force = d / -Math.sin(modifiedVector.angle);
      } else {
        d = o2.drawing.coordinateY + h2.getY() * 1.0 - o1.drawing.coordinateY - h1.getY() * 1.0 - h1.height;
        modifiedVector.force = d;
      }
      this.move(o1, modifiedVector);
      o1.vector = vectors[0];
    } else {
      o1.damage(vectors[0].force);
      o2.push(vectors[0], o1);
      modifiedVector = new Vector(vector);
      if (Math.cos(vector.angle) < 0) {
        d = o1.drawing.coordinateX + h1.getX() * 1.0 - o2.drawing.coordinateX - h2.getX() * 1.0 - h2.width;
        modifiedVector.force = d / -Math.cos(modifiedVector.angle);
      } else if (Math.cos(vector.angle) > 0) {
        d = o2.drawing.coordinateX + h2.getX() * 1.0 - o1.drawing.coordinateX - h1.getX() * 1.0 - h1.width;
        modifiedVector.force = d / Math.cos(modifiedVector.angle);
      } else {
        d = o2.drawing.coordinateX + h2.getX() * 1.0 - o1.drawing.coordinateX - h1.getX() * 1.0 - h1.width;
        modifiedVector.force = d;
      }
      this.move(o1, modifiedVector);
      o1.vector = vectors[1];
    }
  };
  Collide.prototype.returnTop = function (u, vector) {
    if (Math.sin(vector.angle) === 0) return false;
    if (Math.sin(vector.angle) === 1 || Math.sin(vector.angle) === -1) return true;
    if (Math.sin(vector.angle) < 0) return this.collideBottom(u, vector);
    return this.collideTop(u, vector);
  };
  Collide.prototype.collideBottom = function (u, vector) {
    var h1 = u.unit1.hitbox, h2 = u.unit2.hitbox;
    var x1 = u.unit1.object.drawing.coordinateX + h1.getX() * 1.0;
    var y1 = u.unit1.object.drawing.coordinateY + h1.getY() * 1.0;
    var x2 = u.unit2.object.drawing.coordinateX + h2.getX() * 1.0;
    var y2 = u.unit2.object.drawing.coordinateY + h2.getY() * 1.0;
    var function1 = new LinearFunction(new Point(x1 + h1.width, y1 + h1.height), vector);
    var function2 = new LinearFunction(new Point(x1, y1 + h1.height), vector);
    if (infinite(function1.k)) {
      if ((x1 < x2 + h2.width) && (x1 + h1.width > x2)) return true;
      return false;
    }
    if (function1.k === 0) {
      if ((y1 < y2 + h2.height) && (y1 + h1.height > y2)) return false;
      return true;
    }
    var f1 = function1.calculateX(y2);
    var f2 = function2.calculateX(y2);
    if (f1 > x2) if (f2 < (x2 + h2.width)) return true;
    return false;
  };
  Collide.prototype.collideTop = function (u, vector) {
    var h1 = u.unit1.hitbox, h2 = u.unit2.hitbox;
    var x1 = u.unit1.object.drawing.coordinateX + h1.getX() * 1.0;
    var y1 = u.unit1.object.drawing.coordinateY + h1.getY() * 1.0;
    var x2 = u.unit2.object.drawing.coordinateX + h2.getX() * 1.0;
    var y2 = u.unit2.object.drawing.coordinateY + h2.getY() * 1.0;
    var function1 = new LinearFunction(new Point(x1 + h1.width, y1), vector);
    var function2 = new LinearFunction(new Point(x1, y1), vector);
    if (infinite(function1.k)) {
      if ((x1 < x2 + h2.width) && (x1 + h1.width > x2)) return true;
      return false;
    }
    if (function1.k === 0) {
      if ((y1 < y2 + h2.height) && (y1 + h1.height > y2)) return false;
      return true;
    }
    var f1 = function1.calculateX(y2 + h2.height);
    var f2 = function2.calculateX(y2 + h2.height);
    if (f1 > x2) if (f2 < (x2 + h2.width)) return true;
    return false;
  };

  function Collision(gameVariables) {
    this.bottomCollision = new BottomCollision(gameVariables);
    this.futureCollision = new FutureCollision(gameVariables);
    this.collide = new Collide();
  }

  // ---------------------------------------------------------------- threads
  function Falling(gameVariables, collision) { this.gameVariables = gameVariables; this.collision = collision; }
  Falling.prototype.run = function () {
    if (this.gameVariables.gameStates.gameState === 'GAME') { this.checkStanding(); this.checkFalling(); }
  };
  Falling.prototype.checkStanding = function () {
    var w = this.gameVariables.world;
    for (var i = 0; i < w.dinamic.length; i++) {
      var object = w.dinamic[i];
      if (this.collision.bottomCollision.touchingObjects(object).length === 0) {
        w.remove(object, w.dinamic);
        w.add(object, w.falling);
        break; // ConcurrentModificationException in the original
      }
    }
  };
  Falling.prototype.checkFalling = function () {
    var w = this.gameVariables.world;
    for (var i = 0; i < w.falling.length; i++) {
      var object = w.falling[i];
      if (this.collision.bottomCollision.touchingObjects(object).length !== 0) {
        w.remove(object, w.falling);
        w.add(object, w.dinamic);
        break; // ConcurrentModificationException in the original
      }
    }
  };

  function Gravity(gameVariables, collision) {
    this.gameVariables = gameVariables; this.collision = collision;
    this.gravitationalAcceleration = 5.0 / 36; // pixel per frame**2 -- frame .= s/60; pixel .= m/50
  }
  Gravity.prototype.run = function () {
    if (this.gameVariables.gameStates.gameState === 'GAME') {
      var f = this.gameVariables.world.falling;
      for (var i = 0; i < f.length; i++) f[i].addVector(new Vector(Math.PI * 3 / 2, this.gravitationalAcceleration));
    }
  };

  function Move(gameVariables, collision, gravity) {
    this.gameVariables = gameVariables; this.collision = collision; this.gravity = gravity;
    this.n = 1;
    this.limits = [100, 600, 70, 500]; // left, right, top, bottom
  }
  Move.prototype.run = function () {
    if (this.gameVariables.gameStates.gameState === 'GAME') {
      var w = this.gameVariables.world, i;
      var dinamic = w.dinamic.slice(), falling = w.falling.slice();
      for (i = 0; i < dinamic.length; i++) { dinamic[i].vector.validate(); this.functionStanding(dinamic[i]); }
      for (i = 0; i < falling.length; i++) { falling[i].vector.validate(); this.functionFalling(falling[i]); }
    }
  };
  Move.prototype.functionStanding = function (object) {
    var frictionForce = object.getMass() * this.gravity.gravitationalAcceleration * this.avarageFriction(this.collision.bottomCollision.touchingHitboxes(object));
    if (object.vector.force > frictionForce) object.vector.force += -frictionForce;
    else object.vector.force = 0.0;
    this.functionFalling(object);
  };
  Move.prototype.functionFalling = function (object) {
    var target = this.collision.futureCollision.returnAdvancedUnit(object, object.vector);
    if (target === null) {
      this.n = 1;
      this.move(object, object.vector);
      if (object === this.gameVariables.mainCharacter) this.adjustCamera(object);
    } else {
      this.n++;
      if (this.n > 20) {
      } else {
        this.collision.collide.advancedCollision(target);
        this.functionStanding(object);
      }
    }
  };
  Move.prototype.move = function (object, vector) {
    object.addX(Math.cos(vector.angle) * vector.force);
    object.addY(-Math.sin(vector.angle) * vector.force);
  };
  Move.prototype.adjustCamera = function (object) {
    var w = this.gameVariables.world, l = this.limits;
    if (w.getX() + object.getX() < l[0]) w.coordinateX += l[0] - (w.getX() + object.getX());
    if (w.getX() + object.getX() + object.width > l[1]) w.coordinateX += l[1] - (w.getX() + object.getX() + object.width);
    if (w.getY() + object.getY() < l[2]) w.coordinateY += l[2] - (w.getY() + object.getY());
    if (w.getY() + object.getY() + object.height > l[3]) w.coordinateY += l[3] - (w.getY() + object.getY() + object.height);
  };
  Move.prototype.avarageFriction = function (list) {
    var k = 0.0, n = 0;
    for (var i = 0; i < list.length; i++) { k += list[i].hitbox.frictionK; n++; }
    if (n === 0) return 0;
    return k / n;
  };

  // ---------------------------------------------------------------- user input
  function Button(number, name) { this.number = number; this.name = name; this.pressed = false; this.lastPressed = Date.now(); }
  function Binding(name, button) { this.name = name; this.button = button; this.trigger = Date.now(); this.cooldown = 50; }
  Binding.prototype.check = function () {
    if (this.button.pressed) {
      this.button.lastPressed = Date.now();
      if ((Date.now() - this.trigger) > this.cooldown) { this.trigger = Date.now(); return true; }
    }
    return false;
  };
  function ButtonListener() {
    var b = this.buttons = {};
    [[87, 'w'], [83, 's'], [65, 'a'], [68, 'd'], [32, 'space'], [38, 'up'], [40, 'down'], [37, 'left'], [39, 'right']]
      .forEach(function (p) { b[p[0]] = new Button(p[0], p[1]); });
    this.bindings = {
      up: new Binding('up', b[87]), down: new Binding('down', b[83]),
      left: new Binding('left', b[65]), right: new Binding('right', b[68]),
      jump: new Binding('jump', b[32])
    };
  }
  ButtonListener.prototype.keyPressed = function (code) { if (this.buttons[code]) this.buttons[code].pressed = true; };
  ButtonListener.prototype.keyReleased = function (code) { if (this.buttons[code]) this.buttons[code].pressed = false; };
  ButtonListener.prototype.releaseAll = function () { for (var k in this.buttons) this.buttons[k].pressed = false; };

  // ---------------------------------------------------------------- reaction
  function Movements(gameVariables, collision) { this.gameVariables = gameVariables; this.collision = collision; }
  Movements.prototype.jump = function () {
    var mc = this.gameVariables.mainCharacter;
    if (this.collision.bottomCollision.touchingObjects(mc).length !== 0) {
      var vectors = mc.vector.split();
      if (Math.sin(mc.vector.angle) > 0 || vectors[1].force < 0.01) {
        if (vectors[1].force < mc.jumpForce)
          vectors[1].angle = Math.PI / 2;
        vectors[1].force = mc.jumpForce; // not inside the if in the original either
        mc.vector = vectors[0].add(vectors[1]);
      }
    }
  };
  Movements.prototype.moveLeft = function () {
    var mc = this.gameVariables.mainCharacter;
    mc.vector.validate();
    var vectors = mc.vector.split();
    if (Math.cos(vectors[0].angle) > 0) {
      vectors[0].force += -mc.speed;
      mc.vector = vectors[1].add(vectors[0]);
    } else if (vectors[0].force < mc.speed) {
      vectors[0].force = mc.speed;
      mc.vector = vectors[1].add(vectors[0]);
    }
  };
  Movements.prototype.moveRight = function () {
    var mc = this.gameVariables.mainCharacter;
    mc.vector.validate();
    var vectors = mc.vector.split();
    if (Math.cos(vectors[0].angle) < 0) {
      vectors[0].force += -mc.speed;
      mc.vector = vectors[1].add(vectors[0]);
    } else if (vectors[0].force < mc.speed) {
      vectors[0].force = mc.speed;
      mc.vector = vectors[1].add(vectors[0]);
    }
  };
  function Game(buttonListener, gameVariables, collision) {
    this.bindings = buttonListener.bindings;
    this.movements = new Movements(gameVariables, collision);
  }
  Game.prototype.run = function () {
    if (this.bindings.jump.check()) this.movements.jump();
    if (this.bindings.left.check()) this.movements.moveLeft();
    if (this.bindings.right.check()) this.movements.moveRight();
  };

  // ---------------------------------------------------------------- Frame (drawing) and main
  var IMAGE_FILES = {
    'resources/tiles/tile.png': 'assets/tile.png',
    'resources/persons/maincharacter/afb.png': 'assets/afb.png',
    'resources/persons/maincharacter/animations/running/0.png': 'assets/running/0.png',
    'resources/persons/maincharacter/animations/running/1.png': 'assets/running/1.png',
    'resources/persons/maincharacter/animations/running/2.png': 'assets/running/2.png'
  };
  CLOUDY.forEach(function (p, i) { IMAGE_FILES[p] = 'assets/cloudy/' + i + '.png'; });
  var CLEARSKY = 'resources/backgrounds/clearsky.png'; // 10000 x 10000, every pixel rgb(0,162,232)

  function start(canvas, base) {
    var g = canvas.getContext('2d');
    var images = {}, pending = 0;
    Object.keys(IMAGE_FILES).forEach(function (key) {
      var im = new Image(); pending++;
      im.onload = im.onerror = function () { pending--; };
      im.src = (base || '') + IMAGE_FILES[key];
      images[key] = im;
    });

    var gameVariables, collision, falling, gravity, move, buttonListener, game;
    function install() {
      gameVariables = new GameVariables();
      collision = new Collision(gameVariables);
      falling = new Falling(gameVariables, collision);
      gravity = new Gravity(gameVariables, collision);
      move = new Move(gameVariables, collision, gravity);
      var old = buttonListener;
      buttonListener = new ButtonListener();
      if (old) for (var k in old.buttons) buttonListener.buttons[k].pressed = old.buttons[k].pressed;
      game = new Game(buttonListener, gameVariables, collision);
      g.fillStyle = '#000'; g.fillRect(0, 0, canvas.width, canvas.height);
    }
    install();

    function drawView() {
      var world = gameVariables.world, all = world.everything, W = canvas.width, H = canvas.height;
      for (var i = 0; i < all.length; i++) {
        var object = all[i];
        if (object.currentAnimation) object.currentAnimation.update();
        var x = object.getX() + world.getX(), y = object.getY() + world.getY();
        var key = object.drawing.image.image;
        if (key === CLEARSKY) { g.fillStyle = 'rgb(0,162,232)'; g.fillRect(x, y, 10000, 10000); continue; }
        var im = images[key];
        if (!im || !im.complete || !im.naturalWidth) continue;
        if (x >= W || y >= H || x + im.naturalWidth <= 0 || y + im.naturalHeight <= 0) continue; // outside the window
        g.drawImage(im, x, y);
      }
    }
    function tick() {
      falling.run();
      gravity.run();
      move.run();
      if (gameVariables.gameStates.gameState === 'GAME') game.run();
    }

    var STEP = 1000 / 60, last = null, acc = 0, running = true;
    function loop(now) {
      if (!running) return;
      if (last === null) last = now;
      acc += now - last; last = now;
      if (acc > 5 * STEP) acc = 5 * STEP;
      while (acc >= STEP) { tick(); acc -= STEP; }
      drawView();
      requestAnimationFrame(loop);
    }
    requestAnimationFrame(loop);

    var CODES = { KeyW: 87, KeyS: 83, KeyA: 65, KeyD: 68, Space: 32, ArrowUp: 38, ArrowDown: 40, ArrowLeft: 37, ArrowRight: 39 };
    canvas.addEventListener('keydown', function (e) {
      var c = CODES[e.code]; if (c === undefined) return;
      e.preventDefault(); buttonListener.keyPressed(c);
    });
    canvas.addEventListener('keyup', function (e) {
      var c = CODES[e.code]; if (c === undefined) return;
      e.preventDefault(); buttonListener.keyReleased(c);
    });
    canvas.addEventListener('blur', function () { buttonListener.releaseAll(); });

    return {
      restart: install,
      press: function (c) { buttonListener.keyPressed(c); },
      release: function (c) { buttonListener.keyReleased(c); },
      tick: tick, draw: drawView,
      state: function () {
        var w = gameVariables.world, mc = gameVariables.mainCharacter;
        return { worldX: w.coordinateX, worldY: w.coordinateY, x: mc.drawing.coordinateX, y: mc.drawing.coordinateY,
          others: w.everything.filter(function (o) { return !o.properties.fixed && o !== mc; }).map(function (o) { return [o.drawing.coordinateX, o.drawing.coordinateY]; }) };
      },
      stop: function () { running = false; }
    };
  }

  window.Platformer2017 = { start: start };
})();
