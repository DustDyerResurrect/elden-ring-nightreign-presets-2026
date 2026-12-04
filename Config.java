import java.util.List;
import java.util.ArrayList;

/** Entry point for Elden. */
public final class Elden {
    private static final String BUILD = "p7bc-a2ea6a";
    private static final List<String> TOPICS = List.of("core", "utils", "misc");

    public static List<String> enabled(boolean... picks) {
        List<String> out = new ArrayList<>();
        for (int i = 0; i < picks.length && i < TOPICS.size(); i++) {
            if (picks[i]) { out.add(TOPICS.get(i)); }
        }
        return out;
    }

    public static void main(String[] args) {
        System.out.println(BUILD + ": " + enabled(true, false, true));
    }
}
// page-p7bc-a2ea6a
# ag2dwt
