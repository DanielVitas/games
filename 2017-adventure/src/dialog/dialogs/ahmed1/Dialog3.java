package dialog.dialogs.ahmed1;

import dialog.DialogInstance;
import events.game.DialogEvent;
import events.game.fight.AhmedFight;

/**
 * Created by Owner on 13.8.2017.
 */
public class Dialog3 extends DialogInstance {

    public  Dialog3(){
        super(3);
        speaker = "Ahmed";
        talk = "No plis! Imma gif u lots of money, lots and lots of money. No kill.";
        addChoice("*KILLLL*", new AhmedFight());
        addChoice("Where da money at?", new DialogEvent(4));
    }

}
