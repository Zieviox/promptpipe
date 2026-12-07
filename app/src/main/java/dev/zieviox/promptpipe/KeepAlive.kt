package dev.zieviox.promptpipe

import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.app.Service
import android.content.Intent
import android.content.pm.ServiceInfo
import android.os.IBinder

// The background service (R2): keeps the app, its pages and the local API alive, with its
// notification; "Stop" ends it.
class KeepAlive : Service() {
    override fun onBind(intent: Intent?): IBinder? = null

    override fun onStartCommand(intent: Intent?, flags: Int, id: Int): Int {
        if (intent?.action == STOP) {
            stopForeground(STOP_FOREGROUND_REMOVE)
            stopSelf()
            return START_NOT_STICKY
        }
        val manager = getSystemService(NotificationManager::class.java)
        manager.createNotificationChannel(
            NotificationChannel(
                CHANNEL,
                "Running in the background",
                NotificationManager.IMPORTANCE_LOW,
            )
        )
        val open =
            PendingIntent.getActivity(
                this,
                0,
                Intent(this, MainActivity::class.java),
                PendingIntent.FLAG_IMMUTABLE,
            )
        val stop =
            PendingIntent.getService(
                this,
                1,
                Intent(this, KeepAlive::class.java).setAction(STOP),
                PendingIntent.FLAG_IMMUTABLE,
            )
        val note = notification_build(open, stop)
        startForeground(1, note, ServiceInfo.FOREGROUND_SERVICE_TYPE_SPECIAL_USE)
        return START_STICKY
    }

    // The notification is an Iske layout (assets/ui/notification.layout, NotificationLayout.kt).
    private fun notification_build(open: PendingIntent, stop: PendingIntent): Notification {
        val layout = assets.open("ui/notification.layout").bufferedReader().use { it.readText() }
        val parsed = notification_parse(layout, mapOf("PORT" to App.PORT.toString()))
        val runs = mapOf("stop" to stop)
        val builder =
            Notification.Builder(this, CHANNEL)
                .setSmallIcon(android.R.drawable.sym_action_chat)
                .setContentTitle(parsed.title)
                .setContentText(parsed.text)
                .setContentIntent(open)
                .setOngoing(true)
        parsed.actions.forEach { (label, fn) ->
            runs[fn]?.let { builder.addAction(Notification.Action.Builder(null, label, it).build()) }
        }
        return builder.build()
    }

    companion object {
        const val CHANNEL = "background"
        const val STOP = "dev.zieviox.promptpipe.STOP"
    }
}
