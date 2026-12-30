package dialog.dialogs.ahmed1;

import dialog.DialogInstance;
import events.game.ChangeGameStateEvent;
import events.game.EventChain;
import events.game.specific.AhmedRun;
import reaction.Reaction;

/**
 * Created by Owner on 13.8.2017.
 */
public class Dialog2 extends DialogInstance {

    public Dialog2(){
        super(2);
        speaker = "Ahmed";
        talk = "HAHA! Sucer. Imma waste it all on watermelons. And I'm not your real brother, I'm your cousin. " +
                "Later bitch!";
        addDefaultEvent(new EventChain() {
            @Override
            public void addEvents() {
               add(new ChangeGameStateEvent(Reaction.GameState.GAME));
               add(new AhmedRun());
            }
        });
    }

}
