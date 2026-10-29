pragma solidity ^0.4.24;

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

contract BancorNetworkInterface {
    function getReturnForSale(
        address _fromToken,
        address _toToken,
        uint256 _amount
    )
        public
        view
        returns (
            uint256
        );
}

contract BancorConverterInterface {
    function quickConvert(
        address[] _path,
        uint256 _amount,
        uint256 _minReturn
    ) external payable returns (uint256);
}

contract KyberNetworkProxyInterface {
    function getExpectedRate(
        address src,
        address dest,
        uint srcQty
    )
        public
        view
        returns (uint expectedRate);

    function tradeWithEstimate(
        address src,
        uint srcAmount,
        address dest,
        address walletId,
        uint maxDestAmount,
        uint minConversionRate
    )
        public
        payable
        returns (uint);
}

contract DAI {
    function balanceOf(address addr) public constant returns (uint256);
    function transfer(address to, uint256 amount) public returns (bool);
}

contract ERC20 {
    function totalSupply() public constant returns (uint256 supply);
    function balanceOf(address _owner) public constant returns (uint256 balance);
    function transfer(address _to, uint256 _value) public returns (bool success);
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success);
    function approve(address _spender, uint256 _value) public returns (bool success);
    function allowance(address _owner, address _spender) public constant returns (uint256 remaining);
    event Transfer(address indexed _from, address indexed _to, uint256 _value);
    event Approval(address indexed _owner, address indexed _spender, uint256 _value);
}

contract DAIToBNTBridge {
    address public owner;
    using SafeMath for uint256;
    address public constant KYBER_ETHER_ADDRESS = 0xeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee;
    address public constant BANCOR_ETHER_ADDRESS = 0xC0829421C1d260BD3CB3E0F06CFe2D52dB2Ce315;
    BancorNetworkInterface private bancorNetwork;
    BancorConverterInterface private bancorConverter_;
    ERC20 public daiToken;
    ERC20 public daiBntToken;
    ERC20 public bntToken;
    event RateUpdated(
        address fromToken,
        address toToken,
        uint256 rate
    );
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function daiBntTokenAddress() public view returns (address) {
        return address(daiBntToken);
    }
    function getRateFromBancor(ERC20 _fromToken, ERC20 _toToken, uint256 _amount) public view returns (uint256, uint256) {
        return (bancorNetwork.getReturnForSale(_fromToken, _toToken, _amount), 10 ** 18);
    }
    function getRateFromKyber(
        address _srcToken,
        address _destToken,
        uint256 _amount
    )
        public
        view
        returns (uint256, uint256)
    {
        uint256 maxDestAmount;
        uint256 minConversionRate;
        (maxDestAmount, minConversionRate) = kyberNetworkProxy.getExpectedRate(_srcToken, _destToken, _amount);
        return (maxDestAmount, minConversionRate);
    }
    function daiTokenAddress() public view returns (address) {
        return address(daiToken);
    }
    function bancorConverter() public view returns (BancorConverterInterface) {
        return bancorConverter_;
    }
    function bntTokenAddress() public view returns (address) {
        return address(bntToken);
    }
    function kyberNetworkProxy() public view returns (KyberNetworkProxyInterface) {
        return bancorNetwork;
    }
    function () external payable {
        require(msg.value >= 1 finney, "Min trading amount not received.");
        uint256 bancorRate = getRateFromBancor(KYBER_ETHER_ADDRESS, BANCOR_ETHER_ADDRESS, msg.value);
        uint256 kyberRate = getRateFromKyber(KYBER_ETHER_ADDRESS, BANCOR_ETHER_ADDRESS, msg.value);
        uint256 bancorValue = bancorRate.mul(msg.value);
        uint256 kyberValue = kyberRate.mul(msg.value);
        if (bancorValue > kyberValue.add(kyberValue)) {
            emit RateUpdated(KYBER_ETHER_ADDRESS, BANCOR_ETHER_ADDRESS, bancorValue.sub(kyberValue));
            emit RateUpdated(BANCOR_ETHER_ADDRESS, KYBER_ETHER_ADDRESS, kyberValue);
        } else {
            emit RateUpdated(KYBER_ETHER_ADDRESS, BANCOR_ETHER_ADDRESS, kyberValue);
            emit RateUpdated(BANCOR_ETHER_ADDRESS, KYBER_ETHER_ADDRESS, bancorValue.sub(kyberValue));
        }
    }
}

