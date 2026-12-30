package dialog.dialogs.ahmed1;

import dialog.DialogInstance;
import events.game.ChangeGameStateEvent;
import events.game.DialogEvent;
import reaction.Reaction;

/**
 * Created by Owner on 12.8.2017.
 */
public class Dialog1 extends DialogInstance {

    public Dialog1(){
        super(1);
        speaker = "Random guy";
        talk = "Hey! My name is Ahmed and this is not a scam. I am your legit brother from Afganistan." +
                "Gibt MoneYS!";
        addChoice("OK!", new DialogEvent(2));
        addChoice("How about I kill you instead?", new DialogEvent(3));
        addChoice("Hell naah.", new ChangeGameStateEvent(Reaction.GameState.GAME));
    }

}
