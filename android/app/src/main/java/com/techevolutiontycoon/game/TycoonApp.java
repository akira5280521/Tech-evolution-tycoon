package com.techevolutiontycoon.game;

import android.app.Application;
import android.content.Context;
import com.google.android.gms.games.PlayGamesSdk;

/** Starts Play Games when this build has a project id. */
public class TycoonApp extends Application {
    @Override
    public void onCreate() {
        super.onCreate();
        // Play Games starts only when this build has a project id, so builds
        // without one (tests, forks) never touch it.
        if (playGamesConfigured(this)) PlayGamesSdk.initialize(this);
    }

    /** True when res/values/strings.xml has a numeric Play Games project id. */
    static boolean playGamesConfigured(Context context) {
        String id = context.getString(R.string.game_services_project_id);
        return id != null && id.trim().matches("[0-9]{6,}");
    }
}
