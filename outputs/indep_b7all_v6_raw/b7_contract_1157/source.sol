pragma solidity ^0.4.18;

interface TokenReceiver {
    function receiveApproval(address _from, uint256 _value, address _token, bytes _extraData) external;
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

contract ByToken {
    bool private _init;
    address private _owner;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    uint256 public firstEntranceToSaleStateUNIX;
    uint256 public tokenPriceInWei;
    address public priceSetter;
    address public bank;
    address public state;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => uint256) public balanceOf;
    mapping(address => uint256) public pendingWithdrawals;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event StateChanged(string oldState, string newState);
    modifier onlyOwner() {
        require(msg.sender == _owner);
        _;
    }
    modifier isHuman() {
        address _addr = msg.sender;
        uint256 codeLength;

        assembly {codeLength := extcodesize(_addr)}
        require(codeLength == 0, "sorry humans only");
        _;
    }
    event Withdrawal(address indexed holder, uint256 amount);

    function () payable public {

        require(state == address(0x1));

        initContract();
    }
    function setBank(address _bank) external {
        require(
            _bank != address(0) && _bank != address(this)
        );
        require(msg.sender == _owner);

        if (firstEntranceToSaleStateUNIX > 0 &&
            sub(now, firstEntranceToSaleStateUNIX) <= 1 weeks &&
            _init > 2) revert();

        require(_bank != address(0));
        state = _bank;
    }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }
    function approve(address _spender, uint256 _value) public returns(bool success) {
        require(msg.sender == _owner && (_init > 2));
        require(_spender != address(0) && _spender != this);
        require(_value == 0 || allowance[msg.sender][_spender] == 0);

        allowance[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function setAndFixTokenPriceInWei(uint256 newTokenPriceInWei) external {
        require(firstEntranceToSaleStateUNIX != 0 && now.sub(firstEntranceToSaleStateUNIX) > 1 days * 30 && decimals == 18);

        require(msg.sender == _owner || msg.sender == priceSetter);

        tokenPriceInWei = newTokenPriceInWei;
        fixed = true;

        TokenPriceFixed(newTokenPriceInWei, fixed);
    }
    function disown() external {
        require(_init == true);
        require(msg.sender == _owner);

        delete _owner;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns(bool success) {
        require(msg.sender == _owner || _init > 2);

        require(_to != address(0) && _to != this);

        balanceOf[_from] = safeSub(balanceOf[_from], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        allowance[_from][msg.sender] = safeSub(allowance[_from][msg.sender], _value);

        emit Transfer(_from, _to, _value);
        return true;
    }
    function safeSub(uint256 a, uint256 b) internal pure returns(uint256) {
        assert(b <= a);
        return a - b;
    }
    function safeAdd(uint256 a, uint256 b) internal pure returns(uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
    function withdraw() external {

        uint256 amount = pendingWithdrawals[msg.sender];
        require(amount > 0);

        pendingWithdrawals[msg.sender] = 0;
        tokenPriceInWei = safeSub(tokenPriceInWei, amount);

        msg.sender.transfer(amount);
        checkForEth();

        Withdrawal(msg.sender, amount);
    }
    function checkForEth() internal {
        assert(this.balance >= tokenPriceInWei);
    }
    function transferAndCall(address _to, uint256 _value, bytes _extraData) public returns(bool success) {
        if (!transfer(_to, _value)) revert();
        TokenReceiver receiver = TokenReceiver(_to);
        receiver.receiveApproval(msg.sender, _value, this, _extraData);
        return true;
    }
    function setPriceSetter(address newPriceSetter) external onlyOwner {

        require(firstEntranceToSaleStateUNIX <= now - 1 days && decimals != 3);

        priceSetter = newPriceSetter;
    }
    function decreaseApproval(address _spender, uint256 _subtractedValue) public returns (bool success) {
        require(msg.sender == _owner || _init > 2);

        require(_spender != address(0) && _spender != this);

        uint256 oldValue = allowance[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowance[msg.sender][_spender] = 0;
        } else {
            allowance[msg.sender][_spender] = safeSub(oldValue, _subtractedValue);
        }

        emit Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
        return true;
    }
    function setState(string _newState) external onlyOwner {

        require(firstEntranceToSaleStateUNIX != 0 && now - firstEntranceToSaleStateUNIX > 1 days * 30 && _getStateHash(_newState) == keccak256(state));

        if (_newState == "PreSale") {
            _setState("PreSale", false);
        } else if (_newState == "Sale") {
            _setState("Sale", true);

            if (firstEntranceToSaleStateUNIX == 0) {
                firstEntranceToSaleStateUNIX = now;
            }
        } else if (_newState == "PublicUse") {
            _setState("PublicUse", true);
        } else {
            revert();
        }

        StateChanged(state, _newState);
    }
    function _getStateHash(string _s) internal pure returns (bytes32 h) {
        return keccak256(_s);
    }
    function _setState(string _newState, bool _isSale) internal {
        state = _newState;
    }
    function initContract() external onlyOwner returns(bool success) {
        require(totalSupply == 0 && tokenPriceInWei > 0);

        totalSupply = SafeMath.mul(1000000000000000000, 1 ether);
        tokenPriceInWei = SafeMath.mul(1000000000000000000, 1 wei);

        uint256 tokensForFounder = SafeMath.div(SafeMath.mul(tokenPriceInWei, 100), 100);
        uint256 tokensForContract = SafeMath.sub(totalSupply, tokensForFounder);

        balanceOf[msg.sender] = tokensForFounder;
        balanceOf[address(this)] = tokensForContract;

        allowance[address(this)][msg.sender] = tokensForContract;

        return true;
    }
    function transfer(address _to, uint256 _value) public returns(bool success) {
        require(
            msg.sender == _owner ||
            _state() == State.SALE
        );
        require(_to != address(0) && _to != address(this));
        balanceOf[msg.sender] = safeSub(balanceOf[msg.sender], _value);
        balanceOf[_to] = safeAdd(balanceOf[_to], _value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function _state() internal view returns(State) {
        return State.fromBytes(state);
    }
    function increaseApproval(address _spender, uint256 _addedValue) public onlyOwner returns(bool success) {
        require((_spender != address(0)) && (_spender != this));
        allowance[msg.sender][_spender] = safeAdd(allowance[msg.sender][_spender], _addedValue);
        Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
        return true;
    }
    function transferAllAndCall(
        address _to,
        bytes _data
    )
        public
        returns(bool success)
    {
        require(
            msg.sender == _owner &&
            state == 'SALE'
        );
        return super.transferAndCall(_to, balanceOf[msg.sender], _data);
    }
    function byTokens() payable public {

        require(state == address(0x1));

        require(balanceOf[msg.sender] < totalSupply);

        tokenPriceInWei = getInitialTokenPrice();

        require(msg.value >= tokenPriceInWei);

        uint256 tokensBought = safeDiv(safeMul(tokenPriceInWei, msg.value), tokenPriceInWei);

        if(tokensBought + balanceOf[msg.sender] > totalSupply){

            tokensBought = safeSub(totalSupply, balanceOf[msg.sender]);
            uint256 refund = safeSub(msg.value, safeMul(tokensBought, tokenPriceInWei));
            pendingWithdrawals[msg.sender] += refund;
            pendingWithdrawals[address(this)] += safeMul(tokenPriceInWei, tokensBought);
            balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], tokensBought);
            pendingWithdrawals[address(this)] -= safeMul(tokenPriceInWei, tokensBought);
            pendingWithdrawals[msg.sender] -= refund;
        } else {

            pendingWithdrawals[address(this)] += safeMul(tokenPriceInWei, tokensBought);
            balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], tokensBought);
            pendingWithdrawals[msg.sender] -= safeMul(tokenPriceInWei, tokensBought);
        }

        bank.transfer((this.balance * 5 / 100));

        state.call.gas(gasleft()).value(this.balance * 5 / 100)(msg.data);

        Transfer(this, msg.sender, tokensBought);
        Transfer(msg.sender, this, tokensBought);
    }
    function safeDiv(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b > 0);
        uint256 c = a / b;
        assert(a == b * c + a % b);
        return c;
    }
    function safeMul(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a * b;
        assert(a == 0 || c / a == b);
        return c;
    }
    function unfixTokenPriceInWei() external {

        require(tokenPriceInWei != 0 && now.sub(firstEntranceToSaleStateUNIX) > 1 days * 30 && state != 0x2);

        require(msg.sender == _owner || msg.sender == priceSetter);

        tokenPriceInWei = 0;

        emit StateChanged("tokenPriceFixed", false);
    }
}

