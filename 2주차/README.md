# C / C++ 정리 노트

> C와 C++의 기본 개념 + 자주 헷갈리는 포인트 정리.

---

## 목차

1. [C vs C++ 한눈에](#1-c-vs-c-한눈에)
2. [기본 문법·타입](#2-기본-문법타입)
3. [메모리 관리](#3-메모리-관리)
4. [구조체 vs 클래스](#4-구조체-vs-클래스)
5. [포인터 vs 참조](#5-포인터-vs-참조)
6. [문자열 / 입출력](#6-문자열--입출력)
7. [캐스팅과 const](#7-캐스팅과-const)
8. [함수 오버로딩 / 디폴트 인자 / 템플릿](#8-함수-오버로딩--디폴트-인자--템플릿)
9. [OOP: 상속·가상함수·RAII](#9-oop-상속가상함수raii)
10. [스마트 포인터](#10-스마트-포인터)
11. [`static` 세 가지 의미](#11-static-세-가지-의미)
12. [헷갈리는 포인트 모음](#12-헷갈리는-포인트-모음)

---

## 1. C vs C++ 한눈에

| 항목 | C | C++ |
|---|---|---|
| 패러다임 | 절차적 | 절차 + 객체지향 + 제네릭 + 함수형 |
| 메모리 | `malloc` / `free` | `new` / `delete` (+ 스마트 포인터) |
| 문자열 | `char*`, `char[]` | `std::string` |
| I/O | `printf` / `scanf` | `std::cout` / `std::cin` (+ `printf`도 됨) |
| null | `NULL` (= `(void*)0`) | `nullptr` |
| 구조체 | `struct X { ... };` 후 `struct X x;` | `struct`/`class` 둘 다 있음, `X x;` |
| 함수 오버로딩 | 없음 | 있음 |
| 참조(&) | 없음 (포인터만) | 있음 |
| 클래스/상속 | 없음 | 있음 |
| 템플릿 | 없음 (매크로로 흉내) | 있음 |
| 네임스페이스 | 없음 (이름 prefix로 회피) | `namespace` |
| 예외 | `setjmp`/`longjmp` | `try`/`catch`/`throw` |
| 표준 라이브러리 | libc (작음) | STL (컨테이너·알고리즘·이터레이터) |

**규칙:** C 코드는 대부분 C++에서 돌지만, C++ 키워드(`class`, `new`, `template`, `this` …)를 변수명으로 쓴 C 코드는 C++로는 안 돈다.

---

## 2. 기본 문법·타입

### 공통

```c
int   a = 10;       // 정수 (보통 32bit)
long  b = 10L;      // 정수 (32 또는 64bit, 플랫폼 의존)
float c = 1.5f;     // 단정도
double d = 1.5;     // 배정도
char  e = 'A';
```

### `sizeof`는 **컴파일 타임**

```c
int arr[10];
sizeof(arr);     // 40 (int=4 가정)
sizeof(arr)/sizeof(arr[0]);  // 10 — 배열 길이 구하는 관용구
```

단, 배열이 **포인터로 decay된 뒤**에는 못 쓴다:

```c
void f(int a[]) {   // 실제로는 int*
    sizeof(a);      // 포인터 크기 (보통 8), 배열 크기 아님!
}
```

### 초기화 — 쓰레기값 주의

```c
int x;              // 함수 안에서는 쓰레기값 (전역/static이면 0)
int y = 0;          // 안전
int arr[5] = {0};   // 전부 0
int arr2[5] = {};   // C++에서는 전부 0, C99에서는 에러
```

**C++11부터는 균일 초기화:**

```cpp
int x{};      // 0
int x{10};
std::vector<int> v{1, 2, 3};
```

---

## 3. 메모리 관리

### C: `malloc` / `free`

```c
int* p = (int*)malloc(sizeof(int) * 10);  // 초기화 안 됨
if (!p) { /* 실패 처리 */ }
free(p);
p = NULL;   // dangling pointer 방지

int* q = (int*)calloc(10, sizeof(int));   // 0으로 초기화
int* r = (int*)realloc(p, sizeof(int)*20); // 크기 조절
```

### C++: `new` / `delete`

```cpp
int* p = new int(42);         // 단일 객체
int* arr = new int[10];       // 배열
delete p;
delete[] arr;                 // 배열은 반드시 delete[]
```

### 절대 섞지 마라

| 할당 | 해제 |
|---|---|
| `malloc` | **`free`** (❌ `delete`) |
| `new` | **`delete`** (❌ `free`) |
| `new[]` | **`delete[]`** (❌ `delete`) |

### `new`는 생성자 호출, `malloc`은 안 함

```cpp
struct Foo { Foo() { puts("ctor"); } };

Foo* a = new Foo;                       // "ctor" 출력
Foo* b = (Foo*)malloc(sizeof(Foo));     // 아무것도 출력 안 됨 — 미초기화 상태
```

→ **C++에서 `malloc`을 쓰면 안 되는 이유.** 객체가 "살아 있지 않은" 상태로 메모리만 생긴다.

---

## 4. 구조체 vs 클래스

### C의 struct

```c
struct Point { int x, y; };
struct Point p;              // 'struct' 반드시 필요
// 아니면 typedef:
typedef struct { int x, y; } Point;
Point p;
```

### C++의 struct / class

```cpp
struct Point { int x, y; };  // 'struct' 없이 바로 Point p;
class  Point2 { int x, y; };

Point  p;
Point2 q;
```

### `struct` vs `class` 차이 — **기본 접근 제어**

```cpp
struct S { int x; };   // 기본 public
class  C { int x; };   // 기본 private
```

그 외에는 **완전히 같다.** C++에서 `class`와 `struct` 차이는 이 디폴트 한 줄뿐.

---

## 5. 포인터 vs 참조

### 포인터 (C / C++ 공통)

```c
int x = 10;
int* p = &x;    // 주소 저장
*p = 20;        // 역참조
p = NULL;       // 재할당 가능
p = &y;         // 다른 대상 가리키게 가능
```

### 참조 (C++ 전용)

```cpp
int x = 10;
int& r = x;     // x의 별명
r = 20;         // x가 20이 됨
// int& r2;     // ❌ 선언과 동시에 초기화 필수
// r = &y;      // ❌ 재바인딩 불가 — 그냥 y 값을 r(=x)에 대입함
```

| | 포인터 | 참조 |
|---|---|---|
| null 가능 | ✅ | ❌ |
| 재바인딩 | ✅ | ❌ |
| 초기화 필수 | ❌ | ✅ |
| `*` 역참조 필요 | ✅ | ❌ (자동) |
| 산술 연산 (`p++`) | ✅ | ❌ |

**규칙:** 안 바뀌고 반드시 유효하면 **참조**, 선택적이거나 재할당 필요하면 **포인터**.

---

## 6. 문자열 / 입출력

### C의 문자열 = `char*` / `char[]`

```c
char s1[] = "hello";         // 6바이트 ('\0' 포함)
char* s2 = "hello";          // 리터럴 (read-only 영역) — 수정 ❌
s1[0] = 'H';                 // OK
// s2[0] = 'H';              // 런타임 크래시

// 길이: strlen (NULL 종료 전제)
strlen(s1);                   // 5
strcpy(dst, src);             // 복사 — 버퍼 오버플로 위험
strncpy(dst, src, n);         // 그나마 안전하지만 '\0' 안 붙일 수 있음
```

### C++의 `std::string`

```cpp
#include <string>
std::string s = "hello";
s += " world";
s.length();
s[0] = 'H';
if (s == "hello world") { }   // == 연산자 동작
```

→ 길이·용량 관리 자동, 메모리 누수 없음. **C++에서는 특별한 이유 없으면 `std::string`.**

### 입출력

```c
// C
printf("%d %s\n", 42, "hi");
scanf("%d", &x);               // &를 빼먹으면 크래시
```

```cpp
// C++
#include <iostream>
std::cout << 42 << " " << "hi" << std::endl;
std::cin  >> x;                // & 안 붙임 (참조 사용)
```

**`printf` 포맷 지정자 함정:**

| 타입 | 지정자 |
|---|---|
| `int` | `%d` |
| `unsigned` | `%u` |
| `long` | `%ld` |
| `long long` | `%lld` |
| `size_t` | `%zu` |
| `float`/`double` | `%f` |
| `char*` | `%s` |
| `void*` | `%p` |
| 퍼센트 기호 | `%%` |

`%d`에 `long long`을 넘기면 플랫폼 따라 조용히 깨진다.

---

## 7. 캐스팅과 const

### C-style 캐스트 (C / C++ 공통, 하지만 C++에선 지양)

```c
int x = (int)3.14;            // 뭐든 다 되는 만능 — 그래서 위험
```

### C++의 네 가지 캐스트

```cpp
static_cast<int>(3.14);         // 일반 타입 변환 (컴파일 타임 체크)
dynamic_cast<Derived*>(basePtr); // 상속 계층 안전한 다운캐스트 (RTTI, 실패시 nullptr)
const_cast<int*>(constPtr);      // const 제거 — 거의 쓸 일 없음
reinterpret_cast<int*>(ptr);     // 비트 재해석 — 가장 위험
```

**규칙:** C-style `(T)` 캐스트는 위 넷 중 뭐가 일어날지 안 보인다. C++에서는 반드시 네 가지 중 하나를 명시.

### `const` 위치의 의미

```cpp
int        * p;         // 가변 int를 가리키는 가변 포인터
const int  * p;         // const int를 가리키는 가변 포인터  (대상 수정 ❌)
int  const * p;         // 위와 동일 (읽는 법: 오른쪽→왼쪽)
int        * const p;   // 가변 int를 가리키는 const 포인터 (p 재할당 ❌)
const int  * const p;   // 둘 다 const
```

**읽는 법:** `*` 기준 왼쪽 = 가리키는 **대상**의 const, 오른쪽 = **포인터 자체**의 const.

---

## 8. 함수 오버로딩 / 디폴트 인자 / 템플릿

### C에는 오버로딩 없음

```c
int add_i(int a, int b);        // 다른 이름으로 구분해야
double add_d(double a, double b);
```

### C++의 오버로딩

```cpp
int    add(int a, int b)       { return a + b; }
double add(double a, double b) { return a + b; }
// 반환 타입만 다른 건 오버로딩 ❌ — 매개변수가 달라야 함
```

### 디폴트 인자 (C++만)

```cpp
void f(int x, int y = 10, int z = 20);
f(1);           // y=10, z=20
f(1, 2);        // z=20
```

### 템플릿 (C++만)

```cpp
template <typename T>
T max(T a, T b) { return a > b ? a : b; }

max(3, 5);        // T = int
max(3.0, 5.0);    // T = double
max('a', 'b');    // T = char
// max(3, 5.0);   // ❌ 모호 — 명시 필요: max<double>(3, 5.0);
```

**매크로와 다른 점:** 템플릿은 타입 검사됨, 디버거에서 보임, 스코프 있음. **매크로보다 항상 템플릿 선호.**

---

## 9. OOP: 상속·가상함수·RAII

### 기본 클래스

```cpp
class Animal {
public:
    Animal(const std::string& n) : name_(n) {}   // 멤버 초기화 리스트
    virtual ~Animal() = default;                  // 소멸자는 virtual로
    virtual void speak() const { std::cout << "..."; }
protected:
    std::string name_;
};

class Dog : public Animal {
public:
    Dog(const std::string& n) : Animal(n) {}
    void speak() const override { std::cout << "Woof"; }
    //                 ^^^^^^^^ override 꼭 붙여라 — 오타 잡아줌
};
```

### `virtual`의 의미 — **런타임 다형성**

```cpp
Animal* a = new Dog("Rex");
a->speak();        // "Woof" — virtual 덕분
delete a;          // Animal 소멸자가 virtual이 아니면 Dog 소멸자 안 불림 → 누수
```

→ **상속 쓸 거면 소멸자는 반드시 `virtual`.**

### RAII (Resource Acquisition Is Initialization)

C++의 핵심 아이디어: **리소스를 객체 수명에 묶어라.**

```cpp
class File {
    FILE* fp_;
public:
    File(const char* path) : fp_(fopen(path, "r")) {}
    ~File() { if (fp_) fclose(fp_); }   // 스코프 벗어나면 자동 호출
};

void f() {
    File log("x.txt");   // 열림
    // ... 예외가 나도
}                        // 반드시 ~File() 호출 → fclose
```

C의 `goto cleanup;` 패턴을 완전히 대체한다.

---

## 10. 스마트 포인터

> `new`/`delete`를 직접 쓰지 마라. 거의 모든 경우 스마트 포인터가 답.

### `std::unique_ptr` — 유일한 소유자

```cpp
#include <memory>
auto p = std::make_unique<Foo>(args...);
// 스코프 끝나면 자동 delete
// 복사 불가, 이동만 가능
auto q = std::move(p);   // p는 이제 nullptr
```

### `std::shared_ptr` — 참조 카운트 공유

```cpp
auto p = std::make_shared<Foo>();
auto q = p;              // 카운트 2
// 마지막 shared_ptr가 사라질 때 delete
```

### `std::weak_ptr` — 순환 참조 끊기

`shared_ptr`끼리 서로 참조하면 **절대 안 지워진다.** 한쪽을 `weak_ptr`로.

**선택:**
- 소유자 하나? → `unique_ptr`
- 여럿이 공유? → `shared_ptr`
- 관찰만? → `weak_ptr` 또는 raw pointer (nullable 명시 의도)

---

## 11. `static` 세 가지 의미

C++의 `static`은 **맥락에 따라 완전히 다른 의미.** 자주 헷갈린다.

### 1) 파일 스코프 (C / C++) — 내부 연결

```c
// file.c
static int counter = 0;      // 이 파일에서만 보임 (다른 .c에서 extern으로도 못 봄)
static void helper() { }     // 이 파일에서만 호출 가능
```

### 2) 함수 내부 — 수명이 프로그램 전체

```c
int next_id() {
    static int id = 0;       // 처음 호출 때만 0으로 초기화
    return ++id;             // 호출 간에 값 유지
}
```

### 3) 클래스 멤버 (C++) — 인스턴스 아닌 클래스 소속

```cpp
class Counter {
    static int count_;        // 모든 인스턴스가 공유
public:
    static void reset() { count_ = 0; }  // this 없음
};
int Counter::count_ = 0;      // 정의는 .cpp에 (헤더에 쓰면 중복 정의)
```

---

## 12. 헷갈리는 포인트 모음

### `NULL` vs `nullptr` vs `0`

```cpp
void f(int);
void f(char*);

f(NULL);      // ⚠️ NULL은 보통 0 (int) → f(int) 호출됨 — 함정
f(nullptr);   // ✅ 명확히 포인터 → f(char*) 호출
```

**C++에서는 무조건 `nullptr`.**

### `==` vs `=`

```c
if (x = 5) { }   // ⚠️ 대입 후 true. 경고는 뜸
if (x == 5) { }  // ✅ 비교
// 방어: if (5 == x)  — 좌변이 상수면 오타시 컴파일 에러
```

### 배열 ↔ 포인터 decay

```c
void f(int a[]);       // 실제 서명: void f(int* a);
void f(int a[10]);     // 10은 거짓말 — 여전히 int*

int arr[10];
f(arr);                // arr → &arr[0]로 decay
sizeof(arr);           // 40
// 함수 안에서는 sizeof(a) = 포인터 크기
```

→ **배열 크기는 반드시 별도 인자로 넘기거나 `std::span` / `std::array` 사용.**

### `i++` vs `++i`

- 값은 같을 때가 많지만 **의미가 다름.**
- `i++`: 값 반환 후 증가 (임시 복사본 만듦)
- `++i`: 증가 후 값 반환
- **반복자·사용자 정의 타입에선 `++i`가 더 쌈.** 루프에선 `++i` 습관.

### `size_t` vs `int`

```cpp
for (int i = 0; i < v.size(); i++) { }   // ⚠️ signed/unsigned 비교 경고
for (size_t i = 0; i < v.size(); i++) { }  // ✅
for (auto& x : v) { }                     // ✅ 범위 기반 (C++11+)
```

`.size()`는 `size_t` (unsigned). `int`랑 섞으면 큰 배열에서 overflow.

### 헤더 가드 vs `#pragma once`

```c
// 전통적 (완벽히 이식성 있음)
#ifndef MYHEADER_H
#define MYHEADER_H
// ...
#endif
```

```c
// 간편 (대부분 컴파일러 지원)
#pragma once
```

**규칙:** 둘 다 OK. 섞지 말고 하나만 일관되게.

### 선언 vs 정의

```c
extern int x;          // 선언 (헤더에)
int x = 10;            // 정의 (한 .c에만)

void f();              // 선언
void f() { }           // 정의
```

**ODR (One Definition Rule):** 정의는 **단 한 번**. `inline` 또는 `static` 또는 템플릿은 예외.

### `struct` 패딩

```c
struct S {
    char  a;    // 1바이트
    // 3바이트 패딩
    int   b;    // 4바이트 (4바이트 경계 정렬)
    char  c;    // 1바이트
    // 3바이트 패딩 (구조체 전체를 4의 배수로)
};
sizeof(S);     // 12, 6 아님
```

→ 멤버는 **큰 타입부터** 선언하면 패딩이 줄어든다.

### 매크로 함정

```c
#define SQUARE(x) x*x
SQUARE(1+2);        // 1+2*1+2 = 5, 9 아님!
#define SQUARE(x) ((x)*(x))   // 괄호 필수

#define MAX(a,b) ((a) > (b) ? (a) : (b))
MAX(i++, j++);      // ⚠️ i나 j가 두 번 증가할 수 있음
```

→ **C++에서는 매크로 대신 `inline` 함수 또는 `constexpr`.**

### `extern "C"` — 이름 맹글링 방지

```cpp
// C++ 코드에서 C 라이브러리 함수 선언
extern "C" {
    int c_function(int);
}
```

C++는 오버로딩 때문에 함수명을 맹글링(`_Z1fi` 등)한다. C는 안 한다.
링커가 못 찾는다고 하면 이 문제.

### 반환 타입으로 오버로딩 ❌

```cpp
int    f(int x);
double f(int x);    // ❌ 컴파일 에러 — 반환 타입만 다른 건 안 됨
```

### 값 반환 vs 참조 반환

```cpp
int  f();    // 복사본 반환 (RVO로 최적화 되기도 함)
int& g();    // 참조 반환 — 지역 변수면 UB
int* h();    // 포인터 — 지역 변수면 역시 UB

int& bad() {
    int x = 10;
    return x;    // ⚠️ x는 함수 끝나면 사라짐
}
```

### `const` 멤버 함수

```cpp
class Foo {
    int x_;
public:
    int  get()       { return x_; }   // const 객체에서 호출 ❌
    int  get() const { return x_; }   // const 객체에서도 OK
};

const Foo f;
f.get();        // 두 번째 버전 호출됨
```

**읽기만 하는 멤버 함수는 전부 `const` 붙여라.**

### `explicit` 생성자

```cpp
class Vec {
public:
    Vec(int n);     // 의도: n개 원소 벡터 만들기
};

Vec v = 10;        // ⚠️ 암시적 변환으로 Vec(10) 호출 — 보통 원치 않음

class Vec {
public:
    explicit Vec(int n);
};
Vec v = 10;        // ❌ 컴파일 에러
Vec v(10);         // ✅
Vec v = Vec(10);   // ✅
```

**단일 인자 생성자는 거의 항상 `explicit`.**

---

## 참고

- *The C Programming Language* (K&R)
- *Effective C++* / *Effective Modern C++* (Scott Meyers)
- *A Tour of C++* (Bjarne Stroustrup)
- [cppreference.com](https://en.cppreference.com/)

---

*잘못된 설명·추가하면 좋을 개념 있으면 PR / 이슈 환영.*
