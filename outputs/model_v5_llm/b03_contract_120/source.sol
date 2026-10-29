pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 _a, uint256 _b) internal pure returns (uint256 c) {
        if (_a == 0) {
            return 0;
        }

        c = _a * _b;
        assert(c / _a == _b);
        return c;
    }

    function div(uint256 _a, uint256 _b) internal pure returns (uint256) {
        return _a / _b;
    }

    function sub(uint256 _a, uint256 _b) internal pure returns (uint256) {
        assert(_b <= _a);
        return _a - _b;
    }

    function add(uint256 _a, uint256 _b) internal pure returns (uint256 c) {
        c = _a + _b;
        assert(c >= _a);
        return c;
    }
}

contract Presale {
    using SafeMath for uint256;
    State public currentState = State.PRESALE;
    uint256 public totalSupply = 0;
    address public escrow;
    address public tokenManager;
    address public crowdsaleManager;
    uint256 constant public TOKEN_SUPPLY_LIMIT = 300000000 ether;
    uint256 constant public PRICE = 1700 wei;
    uint256 constant public decimals = 18;
    enum State { PRESALE, ICO, PAUSED, ENDED }
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
    event Burn(address indexed burner, uint256 value);
    modifier onlyCrowdsaleManager() {
        require(msg.sender == crowdsaleManager);
        _;
    }
    modifier isCurrentState(State _state) {
        require(currentState == _state);
        _;
    }
    event StateChange(State state);

    function name() public pure returns (string _name) {
        return "SqurEx Private Round SQEX Token";
    }
    function getCurrentState() external view returns (State) {
        return currentState;
    }
    function setCrowdsaleManager(address _crowdsaleManager) external onlyTokenManager isCurrentState(State.PAUSED) {
        crowdsaleManager = _crowdsaleManager;
    }
    function getCrowdsaleManager() external view returns (address) {
        return crowdsaleManager;
    }
    function balanceOf(address _owner) external view returns (uint256) {
        return balances[_owner];
    }
    function withdrawEther() external {
        require(msg.sender == tokenManager);

        if (address(this).balance > 0) {
            escrow.transfer(address(this).balance);
        }
    }
    function setTokenManager(address _tokenManager) external onlyCrowdsaleManager {
        tokenManager = _tokenManager;
    }
    function symbol() external pure returns (string _symbol) {
        return "SQEX";
    }
    function getPrice() external view returns (uint256 price) {
        return PRICE;
    }
    function setPresaleState(State newState) external onlyCrowdsaleManager {
        require(newState > State.PRESALE && newState <= State.ENDED);

        if (currentState == State.PRESALE) {
            require(newState == State.ICO || newState == State.PAUSED);
        } else if (currentState == State.ICO) {
            require(newState == State.PAUSED || newState == State.ENDED);
        } else if (currentState == State.PAUSED) {
            require(newState == State.ICO || newState == State.ENDED);
        } else if (currentState == State.ENDED) {
            require(totalSupply == 0);
        }

        currentState = newState;
        emit StateChange(newState);
    }
    function getStateName(State _state) view internal returns (string) {
        if (_state == State.PRESALE) {
            return "PRESALE";
        } else if (_state == State.ICO) {
            return "ICO";
        } else if (_state == State.PAUSED) {
            return "PAUSED";
        } else if (_state == State.ENDED) {
            return "ENDED";
        }
    }
    function getTokenManager() external view returns (address) {
        return tokenManager;
    }
    function burnTokens(address _burner) external onlyCrowdsaleManager isCurrentState(State.PAUSED) {
        uint256 tokensToBurn = balances[_burner];
        require(tokensToBurn != 0);

        balances[_burner] = 0;
        totalSupply -= tokensToBurn;

        emit Burn(_burner, tokensToBurn);

        if (totalSupply == 0) {
            currentState = State.ENDED;
            emit Ended();
        }
    }
    function getTotalSupply() external view returns (uint256) {
        return totalSupply;
    }
    function buyTokens(address _beneficiary) payable public isCurrentState(State.PRESALE) {
        require(msg.value != 0);

        uint256 tokensToBuy = msg.value.mul(PRICE);
        require(totalSupply.add(tokensToBuy) <= TOKEN_SUPPLY_LIMIT);

        balances[_beneficiary] += tokensToBuy;
        totalSupply += tokensToBuy;
        emit Transfer(this, _beneficiary, tokensToBuy);
    }
}
