.class public final synthetic Ltv/eve/remote/Link$$ExternalSyntheticLambda5;
.super Ljava/lang/Object;
.source "D8$$SyntheticClass"

# interfaces
.implements Ljava/lang/Runnable;


# instance fields
.field public final synthetic f$0:Ljavax/net/ssl/SSLSocket;

.field public final synthetic f$1:Ltv/eve/remote/Link;

.field public final synthetic f$2:Lorg/json/JSONObject;


# direct methods
.method public synthetic constructor <init>(Ljavax/net/ssl/SSLSocket;Ltv/eve/remote/Link;Lorg/json/JSONObject;)V
    .locals 0

    .line 0
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    iput-object p1, p0, Ltv/eve/remote/Link$$ExternalSyntheticLambda5;->f$0:Ljavax/net/ssl/SSLSocket;

    iput-object p2, p0, Ltv/eve/remote/Link$$ExternalSyntheticLambda5;->f$1:Ltv/eve/remote/Link;

    iput-object p3, p0, Ltv/eve/remote/Link$$ExternalSyntheticLambda5;->f$2:Lorg/json/JSONObject;

    return-void
.end method


# virtual methods
.method public final run()V
    .locals 3

    .line 0
    iget-object v0, p0, Ltv/eve/remote/Link$$ExternalSyntheticLambda5;->f$0:Ljavax/net/ssl/SSLSocket;

    iget-object v1, p0, Ltv/eve/remote/Link$$ExternalSyntheticLambda5;->f$1:Ltv/eve/remote/Link;

    iget-object v2, p0, Ltv/eve/remote/Link$$ExternalSyntheticLambda5;->f$2:Lorg/json/JSONObject;

    invoke-static {v0, v1, v2}, Ltv/eve/remote/Link;->$r8$lambda$HXMtC7HSCz8zHfp0-Zh0rwoReG8(Ljavax/net/ssl/SSLSocket;Ltv/eve/remote/Link;Lorg/json/JSONObject;)V

    return-void
.end method
