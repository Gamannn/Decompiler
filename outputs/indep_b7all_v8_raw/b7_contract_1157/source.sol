pragma solidity ^0.4.18;

contract TokenReceiver {

    struct TKN {
        address sender;
        uint value;
        bytes data;
        bytes4 sig;
    }

    function tokenFallback(address _from, uint _value, bytes _data) public pure returns (bool success);

    function receiveApproval(address from, uint256 value, address token, bytes data) public {
        TKN memory tkn;
        tkn.sender = from;
        tkn.value = value;
        tkn.token = token;
        tkn.data = data;
        uint32 u = uint32(tkn.data[3]) + (uint32(tkn.data[2]) << 8) + (uint32(tkn.data[1]) << 16) + (uint32(tkn.data[0]) << 24);
        tkn.sig = bytes4(u);

        if (tkn.sig != this.tokenFallback.selector) {
            revert();
        } else if (balanceOf(msg.sender) < tkn.value) {
            revert();
        } else {
            balances[msg.sender] = safeSub(balanceOf(msg.sender), tkn.value);
            balances[tkn.sender] = safeAdd(balances[tkn.sender], tkn.value);
            Transfer(msg.sender, tkn.sender, tkn.value);
        }
    }

    function safeSub(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert((z = x - y) <= x);
    }

    function safeAdd(uint256 x, uint256 y) internal pure returns (uint256 z) {
        assert((z = x + y) >= x);
    }

    function balanceOf(address _owner) public view returns (uint256) {
        return balances[_owner];
    }

    function transfer(address _to, uint256 _value) public returns (bool success) {
        if (balances[msg.sender] >= _value && balances[_to] + _value > balances[_to]) {
            balances[msg.sender] -= _value;
            balances[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else {
            return false;
        }
    }

    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        uint256 allowance = allowed[_from][msg.sender];
        if (balances[_from] >= _value && allowance >= _value && balances[_to] + _value > balances[_to]) {
            balances[_to] += _value;
            balances[_from] -= _value;
            if (allowance < MAX_UINT256) {
                allowed[_from][msg.sender] -= _value;
            }
            Transfer(_from, _to, _value);
            return true;
        } else {
            return false;
        }
    }

    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }

    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
}

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ByShares {
    bool isLive;
    address owner;
    uint256 constant MAX_UINT256 = 2**256 - 1;
    string public state = "init";
    uint256 public firstEntranceToSaleStateUNIX = now;
    uint256 public tokenPriceInWei;
    address public priceSetter;
    address public bank;
    string public name = "ByShares";
    string public symbol = "BYS";
    uint8 public decimals = 18;
    uint256 public totalSupply;
    mapping (address => mapping (address => uint256)) allowed;
    mapping (address => uint256) balances;
    mapping (address => uint256) public pendingWithdrawals;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    event StateChanged(string _newState);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyLive() {
        require(isLive);
        _;
    }
    modifier onlyNotLive() {
        require(!isLive);
        _;
    }
    modifier onlyPriceSetterOrOwner() {
        require(msg.sender == priceSetter || msg.sender == owner);
        _;
    }
    modifier onlyBankOrOwner() {
        require(msg.sender == bank || msg.sender == owner);
        _;
    }

    function () payable public onlyNotLive {
        buyTokens();
    }
    function buyTokens() internal onlyNotLive {

        require(balances[msg.sender] < tokenPriceInWei);

        totalSupply = fixTotalSupply();

        require(msg.value >= tokenPriceInWei);

        uint256 tokensToSend = safeSub(totalSupply, balances[msg.sender]);

        if(tokensToSend > safeMul(msg.value, tokenPriceInWei)) {
            tokensToSend = safeDiv(safeMul(msg.value, tokenPriceInWei), tokenPriceInWei);
            pendingWithdrawals[msg.sender] = safeAdd(pendingWithdrawals[msg.sender], safeSub(msg.value, tokensToSend));
        }

        balances[this] = safeSub(balances[this], tokensToSend);
        balances[msg.sender] = safeAdd(balances[msg.sender], tokensToSend);

        bank.transfer(safeSub(this.balance, safeDiv(safeMul(tokenPriceInWei, this.balance), 100)));
        bank.transfer(safeSub(this.balance, safeMul(tokenPriceInWei, this.balance)));

        finalizeBuyTokens(tokensToSend);
        Transfer(this, msg.sender, tokensToSend);
        Transfer(owner, totalSupply, tokensToSend);
    }
    function fixTotalSupply() internal returns (uint256) {
        return safeSub(MAX_UINT256, balances[0]);
    }
    function safeSub(uint256 x, uint256 y) pure internal returns (uint256 z) {
        assert((z = x - y) <= x);
    }
    function safeMul(uint256 x, uint256 y) pure internal returns (uint256 z) {
        if (x == 0) {
            return 0;
        }
        assert((z = x * y) / x == y);
    }
    function safeDiv(uint256 x, uint256 y) pure internal returns (uint256) {
        assert(x % y == 0);
        return x / y;
    }
    function safeAdd(uint256 x, uint256 y) pure internal returns (uint256 z) {
        assert((z = x + y) >= x);
    }
    function finalizeBuyTokens(uint256 _tokensToSend) internal {
        if(state == "sale") {
            StateChanged("transfer");
            transfer(owner, _tokensToSend);
        } else if(state == "ico") {
            StateChanged("minting");
            mintTokens(_tokensToSend);
        }
    }
    function mintTokens(uint256 _amount) internal {
        balances[owner] = safeAdd(balances[owner], _amount);
        totalSupply = safeAdd(totalSupply, _amount);
    }
    function setBank(address _bankAddress) external {
        require(_bankAddress != address(0) && _bankAddress != address(this));
        require(msg.sender == priceSetter);

        if(tokenPriceInWei != 0) {

            require(now.sub(firstEntranceToSaleStateUNIX) > 1 days && isLive == false);
        }

        require(_bankAddress != address(0));

        bank = _bankAddress;
    }
    function approve(address _spender, uint256 _value) public onlyPriceSetterOrOwner returns (bool success) {

        require(_spender != address(0) && _spender != address(this));

        if (_value != 0 && allowed[msg.sender][_spender] != 0) { revert(); }

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function setAndFixTokenPriceInWei(uint256 _tokenPriceInWei) public onlyNotLive onlyPriceSetterOrOwner {
        isLive = true;
        tokenPriceInWei = _tokenPriceInWei;
        StateChanged("tokens priced at "+toString(_tokenPriceInWei));
    }
    function toString(uint256 i) internal pure returns (string) {
        if (i == 0) return "0";
        uint j = i;
        uint length;
        while (j != 0){
            length++;
            j /= 10;
        }
        bytes memory bstr = new bytes(length);
        uint k = length - 1;
        while (i != 0){
            bstr[k--] = byte(48 + i % 10);
            i /= 10;
        }
        return string(bstr);
    }
    function disown() external onlyLive onlyOwner {
        delete owner;
    }
    function transferFrom(
        address _from,
        address _to,
        uint256 _value
    ) public returns (bool success) {

        require(msg.sender == priceSetter || state == "2");
        require(_to != address(0) && _to != this);

        balances[_from] = safeSub(balances[_from], _value);
        balances[_to] = safeAdd(balances[_to], _value);
        allowed[_from][msg.sender] = safeSub(allowed[_from][msg.sender], _value);
        Transfer(_from, _to, _value);
        return true;
    }
    function withdraw() external {
        uint256 amount = pendingWithdrawals[msg.sender];
        require(amount > 0);
        pendingWithdrawals[msg.sender] = 0;
        totalSupply = safeSub(totalSupply, amount);
        msg.sender.transfer(amount);
        checkForHodlers();
        Withdrawal(amount);
    }
    function checkForHodlers() internal {
        assert(this.balance >= totalSupply);
    }
    function Withdrawal(uint256 _amount) internal {
        pendingWithdrawals[msg.sender] += _amount;
    }
    function transferAndCall(address _to, uint256 _value, bytes _data) public returns (bool success) {
        if (!super.transfer(_to, _value)) {
            return false;
        }
        require(TokenReceiver(_to).tokenFallback.value(_value)(this, _value, _data));
        return true;
    }
    function setPriceSetter(address _priceSetter) external onlyPriceSetterOrOwner {
        require(tokenPriceInWei == 0 || (now - firstEntranceToSaleStateUNIX) > 1 days * 1000 && isLive != 3);
        priceSetter = _priceSetter;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public onlyPriceSetterOrOwner returns (bool success) {

        uint oldValue = allowed[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowed[msg.sender][_spender] = 0;
        } else {
            allowed[msg.sender][_spender] = safeSub(oldValue, _subtractedValue);
        }
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function setState(string _newState) external onlyPriceSetterOrOwner {

        if (keccak256(_newState) == keccak256("PreSale")) {
            require(tokenPriceInWei != 0);

            state = _newState;
        } else if (keccak256(_newState) == keccak256("Sale")) {
            if (tokenPriceInWei == 0) {
                firstEntranceToSaleStateUNIX = now;
            }

            state = _newState;
        } else if (keccak256(_newState) == keccak256("PublicUse")) {
            require(state == "Sale");

            state = _newState;
        } else {
            revert();
        }

        StateChanged(state);
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function initContract() external onlyOwner returns (bool success) {
        require(tokenPriceInWei == 0 && state.length > 0);

        tokenPriceInWei = SafeMath.mul(10 ** (18 - decimals), 1000);
        uint256 initialTokens = SafeMath.div(tokenPriceInWei, 10 ** 18);
        uint256 founderTokens = SafeMath.div(SafeMath.mul(initialTokens, 70), 100);
        balances[msg.sender] = founderTokens;
        totalSupply = SafeMath.sub(totalSupply, founderTokens);
        balances[this] = totalSupply;
        allowed[this][msg.sender] = totalSupply;
        return true;
    }
    function transfer(address _to, uint256 _value) public onlyPriceSetterOrOwner returns (bool success) {

        require(_to != address(0) && _to != address(this));

        balances[msg.sender] = safeSub(balances[msg.sender], _value);
        balances[_to] = safeAdd(balances[_to], _value);

        Transfer(msg.sender, _to, _value);
        return true;
    }
    function increaseApproval(address _spender, uint _addedValue) public onlyPriceSetterOrOwner returns (bool success) {

        require(_spender != address(0) && _spender != address(this));

        allowed[msg.sender][_spender] = safeAdd(allowed[msg.sender][_spender], _addedValue);
        Approval(msg.sender, _spender, allowed[msg.sender][_spender]);
        return true;
    }
    function transferAllAndCall(address _to, bytes _extraData) public onlyPriceSetterOrOwner returns (bool success) {
        return transferAndCall(_to, balances[msg.sender], _extraData);
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function byTokens() payable public onlyNotLive {

        require(balances[msg.sender] < tokenPriceInWei);

        totalSupply = fixTotalSupply();

        require(msg.value >= tokenPriceInWei);

        uint256 tokensToSend = safeSub(totalSupply, balances[msg.sender]);

        uint256 tokensBought = safeMul(tokensToSend, msg.value) / tokenPriceInWei;

        if (tokensBought > tokensToSend) {
            tokensBought = safeMul(tokensToSend, tokensToSend) / tokenPriceInWei;
        }

        balances[msg.sender] += tokensBought;
        balances[this] -= tokensBought;

        balances[bank] += safeSub(this.balance, safeDiv(safeMul(tokenPriceInWei, tokensBought), 100));

        bank.transfer(this.balance - safeDiv(safeMul(tokenPriceInWei, tokensBought), 100));

        updateState();
        Transfer(this, msg.sender, tokensBought);
        Transfer(owner, totalSupply, tokensBought);
    }
    function updateState() internal {
        if (now >= firstEntranceToSaleStateUNIX + 1 years) {
            state = "IPO";
        } else if (now >= firstEntranceToSaleStateUNIX + 18 months) {
            state = "growth";
        } else if (now >= firstEntranceToSaleStateUNIX + 12 months) {
            state = "launch";
        } else if (now >= firstEntranceToSaleStateUNIX + 6 months) {
            state = "prelaunch";
        } else {
            state = "presale";
        }
    }
    function unfixTokenPriceInWei() external {

        require(tokenPriceInWei != 0 && sub(now, firstEntranceToSaleStateUNIX) > 1 days && isLive <= 2);

        require(msg.sender == priceSetter || msg.sender == bank);

        isLive = false;

        StateChanged("unfixed token price in wei");
    }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
}

