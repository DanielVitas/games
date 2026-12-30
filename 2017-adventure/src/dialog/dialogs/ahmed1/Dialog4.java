package dialog.dialogs.ahmed1;

import dialog.DialogInstance;
import events.game.ChangeGameStateEvent;
import events.game.EventChain;
import events.game.specific.AhmedRun;
import reaction.Reaction;

/**
 * Created by Owner on 13.8.2017.
 */
public class Dialog4 extends DialogInstance {

    public Dialog4(){
        super(4);
        speaker = "Ahmed";
        talk = "HAHA! I lieeeeeeeeeeeeeed!! I'm poor af and I'm not your real brother. NOOOOOOOOB. I'm adda hir!";
        addDefaultEvent(new EventChain() {
            @Override
            public void addEvents() {
                add(new ChangeGameStateEvent(Reaction.GameState.GAME));
                add(new AhmedRun());
            }
        });
    }

}
