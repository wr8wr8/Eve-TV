.class public final Ltv/eve/remote/ScrollInput;
.super Ljava/lang/Object;
.source "ScrollInput.kt"


# annotations
.annotation runtime Lkotlin/Metadata;
    d1 = {
        "\u0000\u001e\n\u0002\u0018\u0002\n\u0002\u0010\u0000\n\u0002\u0008\u0003\n\u0002\u0010\u0007\n\u0002\u0008\u0002\n\u0002\u0010\u0008\n\u0000\n\u0002\u0010\u000b\u0008\u00c6\u0002\u0018\u00002\u00020\u0001B\t\u0008\u0002\u00a2\u0006\u0004\u0008\u0002\u0010\u0003J\u001e\u0010\u0004\u001a\u00020\u00052\u0006\u0010\u0006\u001a\u00020\u00052\u0006\u0010\u0007\u001a\u00020\u00082\u0006\u0010\t\u001a\u00020\n"
    }
    d2 = {
        "Ltv/eve/remote/ScrollInput;",
        "",
        "<init>",
        "()V",
        "delta",
        "",
        "dp",
        "speed",
        "",
        "reverse",
        ""
    }
    k = 0x1
    mv = {
        0x2,
        0x1,
        0x0
    }
    xi = 0x30
.end annotation


# static fields
.field public static final INSTANCE:Ltv/eve/remote/ScrollInput;


# direct methods
.method static constructor <clinit>()V
    .locals 1

    new-instance v0, Ltv/eve/remote/ScrollInput;

    invoke-direct {v0}, Ltv/eve/remote/ScrollInput;-><init>()V

    sput-object v0, Ltv/eve/remote/ScrollInput;->INSTANCE:Ltv/eve/remote/ScrollInput;

    return-void
.end method

.method private constructor <init>()V
    .locals 0

    .line 3
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method


# virtual methods
.method public final delta(FIZ)F
    .locals 2
    .param p1, "dp"    # F
    .param p2, "speed"    # I
    .param p3, "reverse"    # Z

    .line 5
    const/4 v0, 0x3

    const/16 v1, 0x1e

    invoke-static {p2, v0, v1}, Lkotlin/ranges/RangesKt;->coerceIn(III)I

    move-result v0

    int-to-float v0, v0

    mul-float/2addr v0, p1

    const/high16 v1, 0x43200000    # 160.0f

    div-float/2addr v0, v1

    if-eqz p3, :cond_0

    const/4 v1, -0x1

    goto :goto_0

    :cond_0
    const/4 v1, 0x1

    :goto_0
    int-to-float v1, v1

    mul-float/2addr v0, v1

    return v0
.end method
