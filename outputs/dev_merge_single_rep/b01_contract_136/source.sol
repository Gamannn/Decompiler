pragma solidity ^0.4.24;

interface ERC20 {
    function totalSupply() external returns (uint256);

    function balanceOf(address account) external view returns (uint256);

    function transfer(address recipient, uint256 amount) external returns (bool);

    function allowance(address owner, address spender) external view returns (uint256);

    function approve(address spender, uint256 amount) external returns (bool);

    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);

    event Approval(address indexed owner, address indexed spender, uint256 value);
}

interface ERC777 {

    function name() external view returns (string memory);

    function symbol() external view returns (string memory);

    function totalSupply() external view returns (uint256);

    function granularity() external view returns (uint256);

    function balanceOf(address owner) external view returns (uint256);

    function send(address to, uint256 amount) external;

    function send(address to, uint256 amount, bytes calldata userData) external;

    function authorizeOperator(address operator) external;

    function revokeOperator(address operator) external;

    function isOperatorFor(
        address operator,
        address tokenHolder
    )
        external
        view
        returns (bool);

    function operatorSend(
        address from,
        address to,
        uint256 amount,
        bytes calldata userData,
        bytes calldata operatorData
    )
        external;

    function defaultOperators() external view returns (address[] memory);

    function operatorAdditionAllowed(address operator, address tokenHolder) external view returns(bool);

    function holderAdditionAllowed(address operator, address tokenHolder) external view returns(bool);

    function operatorSubtractionAllowed(address operator, address tokenHolder) external view returns(bool);

    function holderSubtractionAllowed(address operator, address tokenHolder) external view returns(bool);

    function operatorBurn(
        address account,
        uint256 amount,
        bytes calldata userData,
        bytes calldata operatorData
    )
        external;

    function burn(uint256 amount, bytes calldata userData) external;

    function burnFrom(address account, uint256 amount, bytes calldata userData) external;

    event Sent(
        address indexed operator,
        address indexed from,
        address indexed to,
        uint256 amount,
        bytes userData,
        bytes operatorData
    );

    event Minted(
        address indexed operator,
        address indexed to,
        uint256 amount,
        bytes userData,
        bytes operatorData
    );

    event Burned(
        address indexed operator,
        address indexed from,
        uint256 amount,
        bytes userData,
        bytes operatorData
    );

    event AuthorizedOperator(address indexed operator, address indexed tokenHolder);

    event RevokedOperator(address indexed operator, address indexed tokenHolder);
}

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ERC20Token {
    address public owner;
    mapping (address => bool) public isERC777;
    mapping (address => mapping (address => bool)) public isApproved;
    mapping (address => mapping (address => uint256)) public balanceOf;
    mapping (address => uint256) public allowance;
    mapping (address => bool) public isSpender;
    address constant public ETH = 0x0;
    address public latestSpender;
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    event Withdrawal(address indexed _token, uint256 _amount);

    function tokensReceived(
        address operator,
        address from,
        address to,
        uint256 value,
        bytes userData,
        bytes operatorData
    )
    public
    {
        if (!isERC777[msg.sender]) isERC777[msg.sender] = true;
        _transfer(operator, from, to, value);
    }
    function _transfer(address _from, address _to, address _asset, uint256 _amount) internal {
        balanceOf[_from][_asset] = safeAdd(balanceOf[_from][_asset], _amount);
        allowance[_from][_asset] = safeAdd(allowance[_from][_asset], _amount);
        emit Transfer(_from, _to, _amount);
    }
    function safeAdd(uint256 x, uint256 y) pure internal returns (uint256 z) {
        assert((z = x + y) >= x);
    }
    function setERC777(address _token) external onlyOwner {
        isERC777[_token] = true;
    }
    function isOwner(address _addr) view public returns (bool) {
        return owner == _addr;
    }
    function withdrawOverflow(address _token) public onlyOwner {
        uint256 _balance = balance(_token, this);
        withdrawTo(msg.sender, _token, _balance);
    }
    function balance(address _token, address _account) internal view returns (uint256) {
        if (_token == ETH) {
            return _account.balance - allowance[_token][msg.sender];
        } else {
            return ERC20(_token).balanceOf(_account) - allowance[_token][msg.sender];
        }
    }
    function withdrawTo(address _receiver, address _token, uint256 _amount) internal {
        if (_token == ETH) {
            msg.sender.transfer(_amount);
        } else {
            require(ERC20(_token).transfer(_receiver, _amount));
        }
    }
    function deposit(address _token, uint256 _amount) payable public {
        if (_token != ETH && msg.value != 0) revert();
        else if (_token == ETH) {
            _deposit(_token, msg.value);
        } else {
            require(ERC777(_token).send.value(0)(msg.sender, this, _amount));
            _deposit(_token, _amount);
        }
    }
    function _deposit(address _token, uint256 _amount) internal {
        balanceOf[_token][msg.sender] = safeAdd(balanceOf[_token][msg.sender], _amount);
        allowance[_token][msg.sender] = safeAdd(allowance[_token][msg.sender], _amount);
        emit Transfer(_token, msg.sender, _amount);
    }
    function removeSpender(address _spender) external onlyOwner {
        delete isSpender[_spender];
        emit Approval(_spender, address(0), 0);
    }
    function unsetERC777(address _token) external onlyOwner {
        delete isERC777[_token];
    }
    function tokenFallback(address from, uint256 value, bytes data) external {

        transferFrom(from, msg.sender, value);
    }
    function transferFrom(address _token, address _from, address _to, uint256 _amount) internal {
        if (_token != ETH) {
            require(isApproved[_from][msg.sender]);
        }

        balanceOf[_token][_from] = safeAdd(balanceOf[_token][_from], _amount);
        allowance[_token][msg.sender] = safeAdd(allowance[_token][msg.sender], _amount);

        emit Transfer(_from, _to, _amount);
    }
    function approve(address _spender) external {

        require(isSpender[_spender]);
        isApproved[msg.sender][_spender] = true;
        emit Approval(msg.sender, _spender, 0);
    }
    function addSpender(address spender) external onlyOwner {
        require(spender != 0x0);
        isSpender[spender] = true;
        latestSpender = spender;
        emit Approval(owner, spender, 0);
    }
    function transfer(address _token, address _from, address _to, uint256 _amount) external {
        require(isSpender[msg.sender]);
        require(isApproved[_from][msg.sender]);
        require(_amount > 0);

        balanceOf[_token][_from] = SafeMath.sub(balanceOf[_token][_from], _amount);
        balanceOf[_token][_to] = SafeMath.add(balanceOf[_token][_to], _amount);
    }
    function transferOwnership(address newOwner) external onlyOwner {
        owner = newOwner;
    }
    function withdraw(address _token, uint256 _amount) public {
        require(balanceOf(_token, msg.sender) >= _amount);

        balanceOf[_token][msg.sender] = safeSub(balanceOf[_token][msg.sender], _amount);
        allowance[_token][msg.sender] = safeSub(allowance[_token][msg.sender], _amount);

        transferTokens(_token, msg.sender, _amount);

        emit Withdrawal(_token, _amount);
    }
    function safeSub(uint256 x, uint256 y) pure internal returns (uint256 z) {
        if (x < y) revert();
        return x - y;
    }
    function transferTokens(address _token, address _to, uint256 _amount) private {
        if (_token == ETH) {
            _to.transfer(_amount);
        } else if (isERC777[_token]) {
            ERC777(_token).send(_to, _amount, "");
        } else {
            require(ERC20(_token).transfer(_to, _amount));
        }
    }
    function unapprove(address _spender) external {
        isApproved[msg.sender][_spender] = false;
        emit Approval(msg.sender, _spender, 0);
    }
}

