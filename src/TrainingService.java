public class TrainingService {
    public boolean canJoin(int freeSpots, boolean activeMember) {
        return freeSpots > 0;
    }

    public String markAttendance(String memberName, boolean attended) {
        return memberName + (attended ? " қатысты" : " қатыспады");
    }

    public String registerForTraining(String memberName, String trainingTitle) {
        return memberName + " -> " + trainingTitle + " (тіркелді)";
    }
}
